"""Tests of the meeting dashboard, against the sample data bundled with the module."""

import json
import unittest
from datetime import date

from apoikia.meetingboard import config
from apoikia.meetingboard.cli import SAMPLE
from apoikia.meetingboard.model import build_board, parse_sections
from apoikia.meetingboard.providers import CachedProvider
from apoikia.meetingboard.web import DATA_SLOT, PAGE, export_page

SETTINGS = config.parse({"organization": "sample", "project_number": 1})


def sample_board(today: str = "2026-11-12"):
    project = json.loads(SAMPLE.read_text(encoding="utf-8"))
    return build_board(project, SETTINGS, date.fromisoformat(today))


class ParseSections(unittest.TestCase):
    def test_answers_are_keyed_by_normalized_heading(self):
        body = "### Purpose\n\nDecide\n\n### Links\n\n- Follow-up of: #12\n"
        self.assertEqual(
            parse_sections(body), {"purpose": "Decide", "links": "- Follow-up of: #12"}
        )

    def test_unanswered_fields_are_dropped(self):
        self.assertEqual(
            parse_sections("### Keywords\n\n_No response_\n\n### Nature\n\nProgress"),
            {"nature": "Progress"},
        )

    def test_free_text_without_headings_yields_nothing(self):
        self.assertEqual(parse_sections("just a note"), {})
        self.assertEqual(parse_sections(None), {})


class BuildBoard(unittest.TestCase):
    def test_meetings_fall_on_the_meeting_weekday_and_start_today(self):
        meetings = sample_board().meetings
        self.assertEqual(
            [s.date for s in meetings], ["2026-11-12", "2026-11-19", "2026-11-26", "2026-12-03"]
        )
        self.assertEqual([s.is_current for s in meetings], [True, False, False, False])

    def test_the_day_after_a_meeting_the_next_meeting_becomes_current(self):
        self.assertEqual(sample_board("2026-11-13").meetings[0].date, "2026-11-19")

    def test_form_answers_feed_the_item(self):
        talk = next(i for i in sample_board().items if i.title.startswith("On the simultaneity"))
        self.assertEqual(
            (talk.kind, talk.nature, talk.keywords),
            ("presentation", "Research", "simultaneity, measurement of time"),
        )
        self.assertEqual(
            talk.material, "https://github.com/sample-lab/notes/blob/main/simultaneity.pdf"
        )
        self.assertNotIn("https://", talk.sections["description"])
        later = next(i for i in sample_board().items if i.title.startswith("Symmetries"))
        self.assertEqual((later.follows, later.deadline), ("#105", "2026-12-10"))

    def test_logistics_entry_takes_author_as_owner_and_assignees_as_addressees(self):
        entry = next(i for i in sample_board().items if i.title.startswith("Spring conference"))
        self.assertEqual((entry.purpose, entry.deadline), ("Decide", "2026-12-04"))
        self.assertEqual(entry.addressees, "William James, Alan Turing")
        self.assertEqual([p.login for p in entry.owners], ["marie-curie"])
        everyone = next(i for i in sample_board().items if i.title.startswith("Computing quota"))
        self.assertIsNone(everyone.addressees)

    def test_project_field_overrides_form_answer(self):
        project = json.loads(SAMPLE.read_text(encoding="utf-8"))
        node = next(
            n for n in project["items"] if n["content"]["title"].startswith("On the simultaneity")
        )
        node["fieldValues"]["nodes"].append({"name": "Tutorial", "field": {"name": "Nature"}})
        talk = next(
            i
            for i in build_board(project, SETTINGS, date(2026, 11, 12)).items
            if i.title.startswith("On the simultaneity")
        )
        self.assertEqual(talk.nature, "Tutorial")

    def test_drafts_become_logistics_entries_and_blockers_are_flagged(self):
        items = sample_board().items
        draft = next(i for i in items if i.number is None)
        self.assertEqual((draft.kind, draft.status), ("logistics", "Proposed"))
        self.assertEqual([i.owners[0].login for i in items if i.blocked], ["alan-turing"])

    def test_entry_open_after_its_meeting_is_in_progress_and_keeps_its_assignee(self):
        entry = next(i for i in sample_board().items if i.title.startswith("Migration of"))
        self.assertEqual(
            (entry.kind, entry.status, entry.addressees),
            ("logistics", "In progress", "Ada Lovelace"),
        )

    def test_cancelled_entry_leaves_the_agenda(self):
        project = json.loads(SAMPLE.read_text(encoding="utf-8"))
        node = next(
            n for n in project["items"] if n["content"]["title"].startswith("Journal club:")
        )
        node["content"].update(state="CLOSED", stateReason="NOT_PLANNED")
        entry = next(
            i
            for i in build_board(project, SETTINGS, date(2026, 11, 12)).items
            if i.title.startswith("Journal club:")
        )
        self.assertEqual((entry.status, entry.open), ("Cancelled", False))

    def test_closed_entry_is_done_and_scheduled_entry_follows_the_date(self):
        project = json.loads(SAMPLE.read_text(encoding="utf-8"))
        node = next(
            n for n in project["items"] if n["content"]["title"].startswith("Journal club:")
        )
        states = {}
        for day in ("2026-11-12", "2026-11-13"):
            board = build_board(project, SETTINGS, date.fromisoformat(day))
            states[day] = next(i for i in board.items if i.title.startswith("Journal club:")).status
        self.assertEqual(states, {"2026-11-12": "Scheduled", "2026-11-13": "In progress"})
        node["content"].update(state="CLOSED", stateReason="COMPLETED")
        board = build_board(project, SETTINGS, date(2026, 11, 13))
        closed = next(i for i in board.items if i.title.startswith("Journal club:"))
        self.assertEqual(closed.status, "Done")

    def test_untyped_and_archived_items_are_ignored(self):
        project = {
            "title": "t",
            "url": "u",
            "field": None,
            "items": [
                {
                    "id": "a",
                    "isArchived": True,
                    "content": {"__typename": "DraftIssue", "title": "x"},
                },
                {
                    "id": "b",
                    "content": {
                        "__typename": "Issue",
                        "title": "y",
                        "state": "OPEN",
                        "labels": {"nodes": [{"name": "bug"}]},
                    },
                },
            ],
        }
        board = build_board(project, SETTINGS, date(2026, 11, 12))
        self.assertEqual((board.items, board.meetings), ((), ()))


class Infrastructure(unittest.TestCase):
    def test_cache_serves_one_read_per_ttl_and_honours_refresh(self):
        class Counting:
            calls = 0

            def get(self, *, refresh=False):
                Counting.calls += 1
                return {"n": Counting.calls}

        now = [0.0]
        cached = CachedProvider(Counting(), ttl=30, clock=lambda: now[0])
        self.assertEqual((cached.get(), cached.get()), ({"n": 1}, {"n": 1}))
        now[0] = 31
        self.assertEqual(cached.get(), {"n": 2})
        self.assertEqual(cached.get(refresh=True), {"n": 3})

    def test_export_embeds_data_without_breaking_out_of_the_script_element(self):
        html = export_page({"title": "</script><script>alert(1)</script>"})
        self.assertNotIn(DATA_SLOT, html)
        self.assertNotIn("</script><script>alert(1)", html)
        self.assertIn(DATA_SLOT, PAGE.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
