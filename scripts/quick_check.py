#!/usr/bin/env python3
"""
Adzly.ai B2B Export Website Quick Engineering Checker (Zero-Dependency CLI)
Uses Python Standard Library only (no pip install required; optional dnspython
or system `dig` for MX/SPF/DMARC checks).

Checks automated technical SEO, GEO machine-readability, RFQ form basics,
and email deliverability DNS records (MX/SPF/DMARC).

Usage:
    python3 scripts/quick_check.py https://example.com
    python3 scripts/quick_check.py https://example.com --markdown report.md

For a 30-second no-install live edge scan, visit: https://adzly.ai/tools/
"""

import argparse
import json
import shutil
import subprocess
import urllib.error
import urllib.request
from urllib.robotparser import RobotFileParser
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse

try:
    import dns.resolver  # optional
    HAS_DNSPYTHON = True
except ImportError:
    HAS_DNSPYTHON = False

USER_AGENT = "AdzlyAuditCLI/1.0 (+https://github.com/adzly-ai/b2b-export-site-audit)"


class AuditHTMLParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.meta_robots = []
        self.canonicals = []
        self.hreflangs = []
        self.h1_texts = []
        self._in_h1 = False
        self._current_h1 = []
        self.json_ld_blocks = []
        self._in_json_ld = False
        self._current_ld = []
        self.table_count = 0
        self.forms = []
        self._in_form = False
        self._current_form_fields = 0

    def handle_starttag(self, tag, attrs):
        t = tag.lower()
        attr_map = {k.lower(): (v or "") for k, v in attrs}

        if t == "meta" and attr_map.get("name", "").lower() == "robots":
            self.meta_robots.append(attr_map.get("content", ""))

        elif t == "link":
            rel_tokens = attr_map.get("rel", "").lower().split()
            if "canonical" in rel_tokens and attr_map.get("href"):
                self.canonicals.append(attr_map["href"])
            if "alternate" in rel_tokens and attr_map.get("hreflang"):
                self.hreflangs.append(attr_map["hreflang"])

        elif t == "h1":
            self._in_h1 = True
            self._current_h1 = []

        elif t == "script" and attr_map.get("type", "").lower().startswith("application/ld+json"):
            self._in_json_ld = True
            self._current_ld = []

        elif t == "table":
            self.table_count += 1

        elif t == "form":
            self._in_form = True
            self._current_form_fields = 0

        elif self._in_form and t in ("input", "textarea", "select"):
            itype = attr_map.get("type", "").lower()
            if itype not in ("hidden", "submit", "button", "reset", "checkbox"):
                self._current_form_fields += 1

    def handle_endtag(self, tag):
        t = tag.lower()
        if t == "h1" and self._in_h1:
            self._in_h1 = False
            txt = " ".join("".join(self._current_h1).split())
            if txt:
                self.h1_texts.append(txt)
        elif t == "script" and self._in_json_ld:
            self._in_json_ld = False
            self.json_ld_blocks.append("".join(self._current_ld).strip())
        elif t == "form" and self._in_form:
            self._in_form = False
            self.forms.append(self._current_form_fields)

    def handle_data(self, data):
        if self._in_h1:
            self._current_h1.append(data)
        if self._in_json_ld:
            self._current_ld.append(data)


def normalize_url(raw_url: str) -> str:
    raw_url = raw_url.strip()
    if not raw_url.startswith(("http://", "https://")):
        return "https://" + raw_url
    return raw_url


def fetch_url(url: str, timeout: int = 12):
    req = urllib.request.Request(
        url,
        headers={"User-Agent": USER_AGENT, "Accept-Language": "en-US,en;q=0.9"},
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw_bytes = resp.read()
            charset = resp.headers.get_content_charset() or "utf-8"
            text = raw_bytes.decode(charset, errors="replace")
            headers = {k.lower(): v for k, v in resp.headers.items()}
            return resp.getcode(), resp.geturl(), headers, text
    except urllib.error.HTTPError as e:
        headers = {k.lower(): v for k, v in e.headers.items()} if e.headers else {}
        return e.code, url, headers, ""


def _resolve_dns_records(name: str, rtype: str):
    if HAS_DNSPYTHON:
        answers = dns.resolver.resolve(name, rtype)
        if rtype == "TXT":
            return [b"".join(r.strings).decode("utf-8", errors="ignore") for r in answers]
        return [str(r.exchange).rstrip(".") if rtype == "MX" else str(r) for r in answers]

    if shutil.which("dig"):
        p = subprocess.run(
            ["dig", "+short", rtype, name],
            capture_output=True, text=True, timeout=6, check=True
        )
        lines = [ln.strip().strip('"') for ln in p.stdout.splitlines() if ln.strip() and not ln.startswith(";")]
        if rtype == "MX":
            return [ln.split()[-1].rstrip(".") for ln in lines if ln.split()]
        return lines

    return None


def check_dns_email(domain: str):
    results = []
    clean_domain = domain.split(":")[0].lower()
    if clean_domain.startswith("www."):
        clean_domain = clean_domain[4:]

    # MX
    try:
        mx = _resolve_dns_records(clean_domain, "MX")
        if mx is None:
            results.append(("16", "DNS Email Auth (MX/SPF/DMARC)", "WARN", "Install dnspython or ensure `dig` is available to run DNS checks"))
            return results
        mx = [host for host in mx if host and host != "."]
        if mx:
            results.append(("04", "MX Record (Domain Email)", "PASS", f"Found {len(mx)} MX record(s): {', '.join(mx[:2])}"))
        else:
            results.append(("04", "MX Record (Domain Email)", "FAIL", f"No MX record found for {clean_domain}"))
    except Exception:
        results.append(("04", "MX Record (Domain Email)", "WARN", "Unable to verify MX records"))

    # SPF
    try:
        txts = _resolve_dns_records(clean_domain, "TXT") or []
        spf_hits = [t for t in txts if "v=spf1" in t.lower()]
        if spf_hits:
            results.append(("16", "SPF Record (Deliverability)", "PASS", spf_hits[0][:80]))
        else:
            results.append(("16", "SPF Record (Deliverability)", "FAIL", "Missing v=spf1 TXT record (high spam/drop risk for RFQ emails)"))
    except Exception:
        results.append(("16", "SPF Record (Deliverability)", "WARN", "Unable to resolve TXT/SPF record"))

    # DMARC
    try:
        dmarcs = _resolve_dns_records(f"_dmarc.{clean_domain}", "TXT") or []
        dmarc_hits = [t for t in dmarcs if "v=dmarc1" in t.lower()]
        if dmarc_hits:
            results.append(("16", "DMARC Record (Deliverability)", "PASS", dmarc_hits[0][:80]))
        else:
            results.append(("16", "DMARC Record (Deliverability)", "WARN", "No v=DMARC1 record found at _dmarc"))
    except Exception:
        results.append(("16", "DMARC Record (Deliverability)", "WARN", "No _dmarc TXT record found"))

    return results


def audit_html(url: str, response_headers: dict, html_text: str):
    """Pure HTML/header analysis helper (also unit-testable offline)."""
    checks = []
    parsed = urlparse(url)
    headers_l = {k.lower(): v for k, v in response_headers.items()}

    parser = AuditHTMLParser()
    parser.feed(html_text)

    # 05: HTTPS & HSTS
    is_https = parsed.scheme == "https"
    hsts = headers_l.get("strict-transport-security")
    if is_https and hsts:
        checks.append(("05", "HTTPS & HSTS", "PASS", "HTTPS active with HSTS header"))
    elif is_https:
        checks.append(("05", "HTTPS & HSTS", "WARN", "HTTPS active, but HSTS header is missing"))
    else:
        checks.append(("05", "HTTPS & HSTS", "FAIL", "Site is not served over HTTPS"))

    # 05: Meta noindex / X-Robots-Tag
    robots_str = " ".join(parser.meta_robots).lower()
    x_robots = headers_l.get("x-robots-tag", "").lower()
    if "noindex" in robots_str or "noindex" in x_robots:
        checks.append(("05", "Noindex Blocker Check", "FAIL", f"Page contains noindex directive ({robots_str or x_robots})"))
    else:
        checks.append(("05", "Noindex Blocker Check", "PASS", "No page-level noindex blocker detected"))

    # 05: Canonical
    if parser.canonicals:
        checks.append(("05", "Canonical Tag", "PASS", parser.canonicals[0][:90]))
    else:
        checks.append(("05", "Canonical Tag", "WARN", "Missing <link rel='canonical'> tag"))

    # 07: H1 tag
    if len(parser.h1_texts) == 1:
        checks.append(("07", "H1 Heading Structure", "PASS", f"Single H1: {parser.h1_texts[0][:60]}"))
    elif len(parser.h1_texts) > 1:
        checks.append(("07", "H1 Heading Structure", "WARN", f"Found {len(parser.h1_texts)} H1 tags (prefer 1 primary H1)"))
    else:
        checks.append(("07", "H1 Heading Structure", "FAIL", "No non-empty H1 tag found"))

    # 07: JSON-LD Schema
    valid_ld_types = []
    for raw_block in parser.json_ld_blocks:
        try:
            data = json.loads(raw_block)
            items = data if isinstance(data, list) else [data]
            for item in items:
                if isinstance(item, dict):
                    if item.get("@type"):
                        valid_ld_types.append(str(item["@type"]))
                    elif isinstance(item.get("@graph"), list):
                        for node in item["@graph"]:
                            if isinstance(node, dict) and node.get("@type"):
                                valid_ld_types.append(str(node["@type"]))
        except Exception:
            pass
    if valid_ld_types:
        checks.append(("07", "JSON-LD Structured Data", "PASS", f"Valid types: {', '.join(dict.fromkeys(valid_ld_types))[:80]}"))
    else:
        checks.append(("07", "JSON-LD Structured Data", "FAIL", "No valid JSON-LD Schema found (hurts SEO & GEO entity trust)"))

    # 08: Multilingual hreflang
    if parser.hreflangs:
        has_xdefault = any(x.lower() == "x-default" for x in parser.hreflangs)
        status = "PASS" if has_xdefault else "WARN"
        checks.append(("08", "Multilingual hreflang", status, f"Detected {len(parser.hreflangs)} hreflang(s): {', '.join(parser.hreflangs[:6])} (x-default: {has_xdefault})"))
    else:
        checks.append(("08", "Multilingual hreflang", "INFO", "No hreflang tags detected (OK if single-language English site)"))

    # 12: GEO Machine Readability (Native HTML tables)
    if parser.table_count > 0:
        checks.append(("12", "GEO Native HTML Spec Tables", "PASS", f"Found {parser.table_count} native HTML <table> element(s) readable by search & AI engines"))
    else:
        checks.append(("12", "GEO Native HTML Spec Tables", "WARN", "No native HTML <table> found; avoid embedding product specs as flat images"))

    # 15: RFQ Form Field Count Heuristic
    if parser.forms:
        max_inputs = max(parser.forms)
        if max_inputs == 0:
            checks.append(("15", "RFQ Form Field Friction", "INFO", "Form tag exists but no visible input fields detected (may render via JS)"))
        elif max_inputs <= 6:
            checks.append(("15", "RFQ Form Field Friction", "PASS", f"Largest form has {max_inputs} visible fields (mobile-friendly B2B range)"))
        else:
            checks.append(("15", "RFQ Form Field Friction", "WARN", f"Largest form has {max_inputs} visible fields (consider trimming for mobile buyers)"))
    else:
        checks.append(("15", "RFQ Form Presence", "INFO", "No static <form> detected on this URL (verify RFQ CTA or JS-mounted form)"))

    return checks


def run_audit(raw_url: str):
    target_url = normalize_url(raw_url)

    all_results = []
    try:
        code, final_url, headers, text = fetch_url(target_url)
        all_results.append(("05", "HTTP Status", "PASS" if code == 200 else "FAIL", f"HTTP {code} ({final_url})"))
        if text:
            all_results.extend(audit_html(final_url, headers, text))
    except Exception as exc:
        all_results.append(("05", "Target Reachability", "FAIL", f"Request failed: {exc}"))
        return all_results

    parsed = urlparse(final_url)
    base_origin = f"{parsed.scheme}://{parsed.netloc}"

    # robots.txt
    try:
        r_code, _, _, r_text = fetch_url(urljoin(base_origin, "/robots.txt"), timeout=8)
        if r_code == 200:
            lines_lower = [ln.strip().lower() for ln in r_text.splitlines()]
            robots = RobotFileParser()
            robots.parse(r_text.splitlines())
            has_sitemap = any(ln.startswith("sitemap:") for ln in lines_lower)
            if not robots.can_fetch("Googlebot", final_url):
                all_results.append(("05", "robots.txt Crawlability", "FAIL", "Googlebot appears blocked for this URL (basic robots.txt check)"))
            else:
                all_results.append(("05", "robots.txt Crawlability", "PASS" if has_sitemap else "WARN", f"Accessible (Sitemap declared: {has_sitemap})"))
        else:
            all_results.append(("05", "robots.txt Crawlability", "WARN", f"HTTP {r_code} at /robots.txt"))
    except Exception as exc:
        all_results.append(("05", "robots.txt Crawlability", "WARN", f"Could not fetch /robots.txt: {exc}"))

    # sitemap.xml
    try:
        s_code, _, _, s_text = fetch_url(urljoin(base_origin, "/sitemap.xml"), timeout=8)
        if s_code == 200 and ("<urlset" in s_text.lower() or "<sitemapindex" in s_text.lower()):
            all_results.append(("05", "XML Sitemap", "PASS", "Valid XML sitemap found at /sitemap.xml"))
        else:
            all_results.append(("05", "XML Sitemap", "WARN", f"/sitemap.xml returned HTTP {s_code} (verify custom path in GSC)"))
    except Exception as exc:
        all_results.append(("05", "XML Sitemap", "WARN", f"Could not fetch /sitemap.xml: {exc}"))

    # DNS Email checks
    all_results.extend(check_dns_email(parsed.hostname))
    return all_results


def format_markdown(url: str, results) -> str:
    lines = [
        "# B2B Export Website Quick Audit Report",
        f"- **Target URL:** {url}",
        "- **Standard:** Adzly.ai 20-Point Engineering Audit (`b2b-export-site-audit`)",
        "",
        "| Ref # | Check | Status | Details |",
        "| :---: | :--- | :---: | :--- |",
    ]
    for ref_id, name, status, detail in results:
        lines.append(f"| #{ref_id} | {name} | **{status}** | {detail} |")
    lines.extend([
        "",
        "---",
        "Next steps: Complete private-account & qualitative checks (#01, #03, #06, #11, #18-#20) using the Excel scorecard in `templates/`, or run a 30-second live edge check at **https://adzly.ai/tools/**.",
    ])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Adzly.ai B2B Export Website Quick Engineering Checker (Zero-Dependency)")
    parser.add_argument("url", help="Target website or product page URL (e.g., https://example.com)")
    parser.add_argument("--markdown", "-m", help="Optional path to save Markdown audit report")
    args = parser.parse_args()

    results = run_audit(args.url)
    print(f"\n=== Adzly.ai Quick Audit: {args.url} ===\n")
    for ref_id, name, status, detail in results:
        print(f"[#{ref_id}] [{status:<4}] {name}: {detail}")

    fails = sum(1 for r in results if r[2] == "FAIL")
    warns = sum(1 for r in results if r[2] == "WARN")
    print(f"\nSummary: {fails} FAIL, {warns} WARN across {len(results)} automated checks.")
    print("Full 12-point live edge scan (no install): https://adzly.ai/tools/\n")

    if args.markdown:
        md = format_markdown(args.url, results)
        with open(args.markdown, "w", encoding="utf-8") as f:
            f.write(md)
        print(f"Markdown report saved to: {args.markdown}")


if __name__ == "__main__":
    main()
