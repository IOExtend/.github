"""Check NuGet aggregation and the data consumed by the README badges."""

import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from nuget_downloads import group_packages, search_packages, write_stats


def package(name, count, repo="Engine"):
    return {"id": name, "totalDownloads": count,
            "projectUrl": f"https://github.com/IOExtend/{repo}"}


class DownloadTests(unittest.TestCase):
    def test_counts_each_package_once_in_its_repository(self):
        packages = [
            package("Engine", 1200) | {"versions": [{"downloads": 1000}]},
            package("Engine.Cli", 40),
            package("Engine.Scene", 0),
            package("OtherName", 10, "Scene"),
            package("Unrelated", 99) | {"projectUrl": "https://github.com/Other/Engine"},
            {"id": "NoProjectUrl", "totalDownloads": 99},
        ]
        with tempfile.TemporaryDirectory() as root:
            directory = Path(root)
            write_stats(group_packages(packages), directory)
            data = json.loads((directory / "downloads.json").read_text(encoding="utf-8"))
            self.assertEqual({"Engine": 1240, "Scene": 10, "IOExtend": 1250}, data["totals"])
            self.assertEqual(0, data["packages"]["Engine"]["Engine.Scene"])
            report = (directory / "README.md").read_text(encoding="utf-8")
            self.assertIn("**1,250 downloads**", report)
            self.assertIn("[OtherName](https://www.nuget.org/packages/OtherName) | 10", report)

    def test_rejects_invalid_counts_duplicates_and_empty_results(self):
        for count in (-1, True, 1.5, "123", None):
            with self.subTest(count=count), self.assertRaises(ValueError):
                group_packages([package("Engine", count)])
        with self.assertRaises(ValueError):
            group_packages([package("Engine", 1), package("ENGINE", 2)])
        with self.assertRaises(ValueError):
            group_packages([])

    def test_missing_package_leaves_previous_files_intact(self):
        with tempfile.TemporaryDirectory() as root:
            directory = Path(root)
            write_stats({"Engine": {"Engine": 4, "Engine.Cli": 3}}, directory)
            before = {file: file.read_bytes() for file in directory.iterdir()}
            with self.assertRaisesRegex(ValueError, "Engine.Cli"):
                write_stats({"Engine": {"Engine": 5}}, directory)
            for file, contents in before.items():
                self.assertEqual(contents, file.read_bytes())

    def test_does_not_replace_an_unrelated_readme(self):
        with tempfile.TemporaryDirectory() as root:
            report = Path(root) / "README.md"
            report.write_text("Keep me", encoding="utf-8")
            with self.assertRaises(FileExistsError):
                write_stats({"Engine": {"Engine": 4}}, report.parent)
            self.assertEqual("Keep me", report.read_text(encoding="utf-8"))

    @patch("nuget_downloads.fetch_json")
    def test_rejects_incomplete_search(self, fetch):
        fetch.side_effect = [
            {"resources": [{"@type": "SearchQueryService", "@id": "https://example.org/"}]},
            {"totalHits": 2, "data": [package("Engine", 4)]},
        ]
        with self.assertRaisesRegex(ValueError, "Incomplete"):
            search_packages()
        url = fetch.call_args.args[0]
        self.assertIn("prerelease=true", url)
        self.assertIn("semVerLevel=2.0.0", url)
