#!/usr/bin/env python3
"""Check that the static site has its required entry point and local assets."""

from html.parser import HTMLParser
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple
from urllib.parse import urlsplit
import sys


ROOT = Path(__file__).resolve().parents[1]
ENTRY = ROOT / "index.html"


class SiteParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.tags: Set[str] = set()
        self.html_attributes: Dict[str, Optional[str]] = {}
        self.title_text: List[str] = []
        self.in_title = False
        self.has_description = False
        self.local_references: List[str] = []

    def handle_starttag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        self.tags.add(tag)
        attributes = dict(attrs)
        if tag == "html":
            self.html_attributes = attributes
        if tag == "title":
            self.in_title = True
        if tag == "meta" and attributes.get("name", "").lower() == "description":
            self.has_description = bool(attributes.get("content", "").strip())
        for attribute in ("href", "src"):
            value = attributes.get(attribute)
            if value:
                self._collect_local_reference(value)

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self.in_title = False

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title_text.append(data)

    def _collect_local_reference(self, value: str) -> None:
        value = value.strip()
        if not value or value.startswith(("#", "//")):
            return
        parsed = urlsplit(value)
        if parsed.scheme or parsed.netloc:
            return
        self.local_references.append(parsed.path)


def main() -> int:
    if not ENTRY.is_file():
        print("Missing root entry point: index.html", file=sys.stderr)
        return 1

    source = ENTRY.read_text(encoding="utf-8")
    if not source.lstrip().lower().startswith("<!doctype html"):
        print("index.html must start with an HTML doctype", file=sys.stderr)
        return 1

    parser = SiteParser()
    parser.feed(source)
    parser.close()

    failures: list[str] = []
    for required_tag in ("html", "head", "body", "title"):
        if required_tag not in parser.tags:
            failures.append(f"Missing <{required_tag}> element")
    if parser.html_attributes.get("lang") != "ar":
        failures.append("The root <html> element must declare lang=\"ar\"")
    if parser.html_attributes.get("dir") != "rtl":
        failures.append("The root <html> element must declare dir=\"rtl\"")
    if "Boda" not in "".join(parser.title_text):
        failures.append("The page title must identify Boda")
    if not parser.has_description:
        failures.append("A non-empty meta description is required")

    for reference in parser.local_references:
        target = (ROOT / reference.lstrip("/")).resolve()
        try:
            target.relative_to(ROOT)
            is_inside_root = True
        except ValueError:
            is_inside_root = False
        if not is_inside_root or not target.is_file():
            failures.append(f"Missing or unsafe local asset reference: {reference}")

    if failures:
        print("\n".join(f"ERROR: {failure}" for failure in failures), file=sys.stderr)
        return 1

    print("Site structure and local asset references are valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
