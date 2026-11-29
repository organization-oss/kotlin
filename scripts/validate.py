#!/usr/bin/env python3
from __future__ import annotations

import argparse
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def balanced(path: Path, open_char: str = "{", close_char: str = "}") -> bool:
    text = path.read_text(encoding="utf-8")
    return text.count(open_char) == text.count(close_char)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    root = Path(ap.parse_args().root)
    pom = root / "pom.xml"
    if not pom.is_file():
        print("missing pom.xml", file=sys.stderr)
        return 1
    try:
        ET.parse(pom)
    except ET.ParseError as exc:
        print(f"pom.xml: {exc}", file=sys.stderr)
        return 1
    build_files = [root / "build.gradle.kts", root / "settings.gradle.kts"]
    for path in build_files:
        if not path.is_file():
            print(f"missing {path}", file=sys.stderr)
            return 1
        if not balanced(path):
            print(f"{path}: unbalanced braces", file=sys.stderr)
            return 1
    kotlin = sorted((root / "src").rglob("*.kt"))
    java = sorted((root / "src").rglob("*.java"))
    if not kotlin or not java:
        print("need both Kotlin and Java sources", file=sys.stderr)
        return 1
    for path in kotlin + java:
        text = path.read_text(encoding="utf-8")
        if "package " not in text:
            print(f"{path}: missing package", file=sys.stderr)
            return 1
        if not balanced(path):
            print(f"{path}: unbalanced braces", file=sys.stderr)
            return 1
    reused = root / "src/main/java/com/gardusigustavo/packagejava/Answer.java"
    if not reused.is_file():
        print(f"missing reused Java source: {reused}", file=sys.stderr)
        return 1
    wrapper = (root / "src/main/kotlin/com/gardusigustavo/kotlin/Answer.kt").read_text(encoding="utf-8")
    if "JavaAnswer.value()" not in wrapper:
        print("Kotlin Answer must delegate to the reused Java Answer", file=sys.stderr)
        return 1
    print(f"kotlin validation ok ({len(kotlin)} kt, {len(java)} java)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
