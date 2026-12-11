#!/usr/bin/env python3
"""Inventory a saved public HTML response without fetching or running its contents."""

import argparse
import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit


def web_url(value):
    parts = urlsplit(value)
    if parts.scheme not in {"http", "https"} or not parts.hostname or parts.username is not None:
        raise ValueError("use an absolute public HTTP(S) URL without credentials")
    return value


def schema_types(value):
    if isinstance(value, list):
        for item in value:
            yield from schema_types(item)
    elif isinstance(value, dict):
        for key, item in value.items():
            if key == "@type":
                types = item if isinstance(item, list) else [item]
                yield from (name for name in types if isinstance(name, str))
            else:
                yield from schema_types(item)


class Snapshot(HTMLParser):
    def __init__(self):
        super().__init__()
        self.base = None
        self.canonical = []
        self.links = []
        self.robots = []
        self.descriptions = []
        self.blocks = {"title": [], "h1": [], "script": []}
        self.capture = None
        self.ignored = 0

    def handle_starttag(self, tag, attrs):
        attrs = {key: value or "" for key, value in attrs}
        if tag in {"template", "noscript", "svg", "style"}:
            self.ignored += 1
        if self.ignored:
            return
        href = attrs.get("href", "").strip()
        if tag == "base" and "href" in attrs and self.base is None:
            self.base = href
        elif tag == "link" and "canonical" in attrs.get("rel", "").lower().split():
            self.canonical.append(href)
        elif tag == "a" and href:
            self.links.append(href)
        elif tag == "meta":
            name = attrs.get("name", "").strip().lower()
            content = attrs.get("content", "").strip()
            if name in {"robots", "googlebot", "bingbot"}:
                self.robots.append({"agent": name, "content": content})
            elif name == "description":
                self.descriptions.append(content)
        elif tag in {"title", "h1"}:
            self.capture = tag
            self.blocks[tag].append([])
        elif tag == "script":
            if attrs.get("type", "").split(";")[0].strip().lower() == "application/ld+json":
                self.capture = tag
                self.blocks[tag].append([])

    def handle_endtag(self, tag):
        if tag in {"template", "noscript", "svg", "style"}:
            self.ignored = max(0, self.ignored - 1)
        elif not self.ignored and tag == self.capture:
            self.capture = None

    def handle_data(self, data):
        if self.capture and not self.ignored:
            self.blocks[self.capture][-1].append(data)

    def report(self, url, expected):
        base = urljoin(url, self.base or "")
        canonical = [urljoin(base, href) if href else "" for href in self.canonical]
        links = [urljoin(base, href) for href in self.links]
        result = {
            "url": url,
            "canonical": canonical,
            "expected_canonical": expected,
            "robots": self.robots,
            "descriptions": self.descriptions,
            "http_links": sorted({link for link in links if urlsplit(link).scheme in {"http", "https"}}),
            "json_ld": [],
            "review": [],
        }
        review = result["review"]
        for tag in ("title", "h1"):
            result[tag] = [" ".join("".join(parts).split()) for parts in self.blocks[tag]]
            if not any(result[tag]):
                review.append(f"missing_or_empty_{tag}")
        if len(result["title"]) > 1:
            review.append("multiple_titles")
        if len(canonical) > 1:
            review.append("multiple_canonicals")
        if expected and canonical != [expected]:
            review.append("canonical_differs_from_expected")
        for rule in self.robots:
            if re.search(r"\b(noindex|none)\b", rule["content"], re.IGNORECASE):
                review.append(f"{rule['agent']}_index_restriction")
        for number, parts in enumerate(self.blocks["script"], 1):
            try:
                data = json.loads("".join(parts))
                result["json_ld"].append({"block": number, "types": sorted(set(schema_types(data)))})
            except json.JSONDecodeError as error:
                result["json_ld"].append({"block": number, "error": error.msg, "line": error.lineno})
                review.append(f"invalid_json_ld_block_{number}")
        return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("html", type=Path)
    parser.add_argument("--url", required=True, type=web_url)
    parser.add_argument("--expected-canonical", type=web_url)
    args = parser.parse_args()
    page = Snapshot()
    try:
        page.feed(args.html.read_text(encoding="utf-8-sig"))
        page.close()
        result = page.report(args.url, args.expected_canonical)
    except (OSError, ValueError, RecursionError) as error:
        parser.error(str(error))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
