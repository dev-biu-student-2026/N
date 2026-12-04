#!/usr/bin/env python3
"""Print other spellings of a Hungarian family name or town name.

Old records spell the same name in different ways. Type one spelling
and this program prints more spellings to try in a search box.

    python3 name_variants.py Weisz
"""
import re
import sys
import unicodedata

# Each rule: (letters to look for, letters to write instead).
RULES = [
    (r"sz", "ss"),            # Weisz -> Weiss
    (r"ss", "sz"),            # Gross -> Grosz
    (r"cz", "c"),             # Rácz -> Rác ("cz" is the old way to write "c")
    (r"c(?![hsz])", "cz"),    # Rác -> Rácz
    (r"cz", "tz"),            # Schwarcz -> Schwartz
    (r"tz", "cz"),            # Schwartz -> Schwarcz
    (r"w", "v"),              # Weisz -> Veisz
    (r"v", "w"),              # Vidor -> Widor
    (r"nn", "n"),             # Friedmann -> Friedman
    (r"th", "t"),             # Tóth -> Tót
    (r"sch", "s"),            # Schwarcz -> Swarcz
    (r"(?<![glnt])y$", "i"),  # Kállay -> Kállai (but Nagy stays Nagy)
    (r"i$", "y"),             # Kállai -> Kállay
]

MAX_SPELLINGS = 30


def without_accents(text):
    """Kovács -> Kovacs."""
    letters = unicodedata.normalize("NFD", text)
    return "".join(ch for ch in letters if not unicodedata.combining(ch))


def variants(name):
    """Return a list of spellings. The spelling you typed comes first."""
    start = name.strip().lower()
    if not start:
        return []

    found = [start]
    to_check = [start]
    while to_check and len(found) < MAX_SPELLINGS:
        current = to_check.pop(0)
        for pattern, replacement in RULES:
            changed = re.sub(pattern, replacement, current)
            if changed not in found and len(found) < MAX_SPELLINGS:
                found.append(changed)
                to_check.append(changed)

    # Many websites and foreign records leave out the accents.
    for spelling in list(found):
        plain = without_accents(spelling)
        if plain not in found:
            found.append(plain)

    return [spelling.title() for spelling in found]


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 name_variants.py NAME")
        return 1
    for spelling in variants(" ".join(sys.argv[1:])):
        print(spelling)
    return 0


if __name__ == "__main__":
    sys.exit(main())
