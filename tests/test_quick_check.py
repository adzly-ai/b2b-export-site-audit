import json
from pathlib import Path
import unittest
from unittest.mock import patch

from scripts import quick_check as cli


class QuickCheckTests(unittest.TestCase):
    def test_redirect_and_bot_specific_rules(self):
        with patch.object(cli, "fetch_url", side_effect=[
            (200, "https://www.example.org/products", {}, "<h1>Products</h1>"),
            (200, "", {}, "User-agent: OtherBot\nDisallow: /\nSitemap: https://www.example.org/sitemap.xml"),
            (200, "", {}, "<urlset/>"),
        ]) as fetch, patch.object(cli, "check_dns_email", return_value=[]) as dns:
            results = cli.run_audit("http://example.org")
        self.assertEqual(fetch.call_args_list[1].args[0], "https://www.example.org/robots.txt")
        self.assertEqual(fetch.call_args_list[2].args[0], "https://www.example.org/sitemap.xml")
        dns.assert_called_once_with("www.example.org")
        self.assertIn(("robots.txt Crawlability", "PASS"), [row[1:3] for row in results])

    def test_blocked_product_path(self):
        with patch.object(cli, "fetch_url", side_effect=[
            (200, "https://example.org/items/a", {}, ""),
            (200, "", {}, "User-agent: *\nDisallow: /items/"),
            (200, "", {}, "<urlset/>"),
        ]), patch.object(cli, "check_dns_email", return_value=[]):
            results = cli.run_audit("example.org/items/a")
        self.assertIn(("robots.txt Crawlability", "FAIL"), [row[1:3] for row in results])

    def test_null_mx(self):
        with patch.object(cli, "_resolve_dns_records", side_effect=[[""], [], []]):
            self.assertEqual(cli.check_dns_email("example.org")[0][2], "FAIL")

    def test_scoring_and_cli_coverage(self):
        path = Path(__file__).resolve().parents[1] / "rules/audit-20-points.json"
        rules = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual([c["id"] for c in rules["checks"] if c["cli_supported"]],
                         ["04", "05", "07", "08", "12", "15", "16"])
        for half_points in range(41):
            tiers = rules["scoring"]["tiers"]
            self.assertEqual(sum(t["min"] <= half_points * 2.5 <= t["max"] for t in tiers), 1)
