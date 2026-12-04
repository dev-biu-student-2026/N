#!/usr/bin/env python3
"""Read a Hungarian date and print it in English.

Hungarian records write dates as year, month, day.

    python3 read_date.py "1923. május 14."
    14 May 1923
"""
import datetime
import re
import sys

ENGLISH_MONTHS = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
]

# Three ways a record can write the month: full name, short name, Roman number.
MONTH_NUMBERS = {
    "január": 1, "február": 2, "március": 3, "április": 4,
    "május": 5, "június": 6, "július": 7, "augusztus": 8,
    "szeptember": 9, "október": 10, "november": 11, "december": 12,
    "jan": 1, "febr": 2, "márc": 3, "ápr": 4, "máj": 5, "jún": 6,
    "júl": 7, "aug": 8, "szept": 9, "okt": 10, "nov": 11, "dec": 12,
    "i": 1, "ii": 2, "iii": 3, "iv": 4, "v": 5, "vi": 6,
    "vii": 7, "viii": 8, "ix": 9, "x": 10, "xi": 11, "xii": 12,
}


def read_date(text):
    """Return (year, month, day). Month and day are None if they are missing.

    Return None if the text is not a date this program can read.
    """
    words = re.findall(r"[0-9]+|[^\W\d_]+", text.lower())

    year = month = day = None
    for word in words:
        if year is None:
            if word.isdigit() and len(word) == 4:
                year = int(word)
        elif month is None:
            if word in MONTH_NUMBERS:
                month = MONTH_NUMBERS[word]
            elif word.isdigit() and 1 <= int(word) <= 12:
                month = int(word)
        elif day is None:
            if word.isdigit():
                day = int(word)

    if year is None:
        return None
    if month is not None and day is not None:
        try:
            datetime.date(year, month, day)
        except ValueError:
            return None  # for example 30 February
    return (year, month, day)


def in_english(text):
    """'1923. május 14.' -> '14 May 1923'. Return None if it cannot be read."""
    date = read_date(text)
    if date is None:
        return None
    year, month, day = date
    if month is None:
        return str(year)
    if day is None:
        return f"{ENGLISH_MONTHS[month - 1]} {year}"
    return f"{day} {ENGLISH_MONTHS[month - 1]} {year}"


def main():
    if len(sys.argv) < 2:
        print('Usage: python3 read_date.py "1923. május 14."')
        return 1
    result = in_english(" ".join(sys.argv[1:]))
    if result is None:
        print("Could not read this date.")
        return 1
    print(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
