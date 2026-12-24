#!/usr/bin/env python3
"""Compile uz/LC_MESSAGES/messages.po into the two files Superset loads.

messages.mo   - used by the Superset backend (Flask-Babel)
messages.json - used by the Superset frontend (Jed 1.x format)

Usage:  pip install babel polib  &&  python build.py
"""
import json
import sys
from pathlib import Path

import polib
from babel.messages.mofile import write_mo
from babel.messages.pofile import read_po

HERE = Path(__file__).resolve().parent / "uz" / "LC_MESSAGES"
PO, MO, JS = HERE / "messages.po", HERE / "messages.mo", HERE / "messages.json"


def main() -> int:
    with PO.open("rb") as fh:
        catalog = read_po(fh, locale="uz")
    problems = 0
    for message, errors in catalog.check():
        for error in errors:
            problems += 1
            print(f"{PO.name}: {message.id!r}: {error}", file=sys.stderr)
    if problems:
        return 1

    with MO.open("wb") as fh:
        write_mo(fh, catalog)

    po = polib.pofile(str(PO))
    data = {
        "": {
            "domain": "superset",
            "lang": po.metadata["Language"],
            "plural_forms": po.metadata["Plural-Forms"],
        }
    }
    for entry in po:
        if entry.obsolete:
            continue
        if entry.msgid_plural:
            data[entry.msgid] = [entry.msgstr_plural[i] for i in sorted(entry.msgstr_plural)]
        else:
            data[entry.msgid] = [entry.msgstr]
    JS.write_text(
        json.dumps({"domain": "superset", "locale_data": {"superset": data}}, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8",
    )
    print(f"{len(data) - 1} strings compiled")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
