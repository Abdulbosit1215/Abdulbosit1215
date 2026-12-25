"""Offline checks for the scheduled public profile report."""
from datetime import date
import unittest
from unittest.mock import patch

import weekly


class ReportTests(unittest.TestCase):
    def test_uses_complete_weeks_across_new_year(self):
        mondays, end = weekly.period(date(2027, 1, 3))  # Sunday UTC
        self.assertEqual(mondays[0], date(2026, 11, 30))
        self.assertEqual(end, date(2026, 12, 27))
        mondays, end = weekly.period(date(2027, 1, 4))
        self.assertEqual(mondays[-1], date(2026, 12, 28))
        self.assertEqual(end, date(2027, 1, 3))

    def test_pagination_and_week_boundaries(self):
        def commit(key, stamp):
            return {"sha": str(key), "commit": {"committer": {"date": stamp}}}

        first = [commit(i, "2026-12-20T23:59:59Z") for i in range(100)]
        last = [first[-1], commit("early", "2026-11-22T23:59:59Z"),
                commit("late", "2026-12-21T00:00:00Z"),
                commit("start", "2026-11-23T00:00:00Z"),
                commit("next", "2026-11-30T00:00:00Z")]
        with patch.object(weekly, "read", side_effect=[first, last]) as fetch:
            totals = weekly.counts("VibeStudio", date(2026, 11, 23), date(2026, 12, 20))
        self.assertEqual(totals, [1, 1, 0, 100])
        self.assertIn("&page=2", fetch.call_args.args[0])

    def test_npm_response_validation(self):
        start, end = date(2026, 12, 14), date(2026, 12, 20)
        report = {"package": "demo", "start": str(start), "end": str(end), "downloads": 0}
        latest = {"name": "demo", "version": "1.2.3"}
        with patch.object(weekly, "read", side_effect=[report, latest]):
            self.assertEqual(weekly.package_info("demo", start, end)[:2], ("1.2.3", 0))
        for bad, release in [(dict(report, end="2026-12-19"), latest),
                             (dict(report, downloads=-1), latest),
                             (report, dict(latest, version="<tag>"))]:
            with patch.object(weekly, "read", side_effect=[bad, release]):
                with self.assertRaises(ValueError):
                    weekly.package_info("demo", start, end)


if __name__ == "__main__":
    unittest.main()
