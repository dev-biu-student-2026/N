# Hungarian Roots: First Steps

A very simple guide for people who are just starting to look for family roots in Hungary.

You do not need any special knowledge. Follow the steps in order.

## Step 1: Write down what you already know

For each person, write:

- Full name. For a married woman, also her name before marriage.
- Town or village.
- Year of birth, marriage and death. A guess such as "around 1900" is fine.
- Names of parents, brothers and sisters.

Ask older relatives. Look at old letters, photos (the back side too), passports and gravestones.

## Step 2: Find the town

Borders changed. Before 1920 Hungary was much bigger. Many towns that were in Hungary are now in Slovakia, Ukraine, Romania, Serbia, Croatia or Austria, and they have a different name there.

| Hungarian name | Name today | Country today |
| --- | --- | --- |
| Pozsony | Bratislava | Slovakia |
| Kassa | Košice | Slovakia |
| Kolozsvár | Cluj-Napoca | Romania |
| Nagyvárad | Oradea | Romania |
| Munkács | Mukachevo | Ukraine |
| Szabadka | Subotica | Serbia |

Write down both names of your town. Search with both.

## Step 3: Try other spellings

The same name was written in different ways. For example: Weisz and Weiss, Schwarcz and Schwartz, Tóth and Tot.

The small program in this repository prints spellings to try:

```
python3 name_variants.py Weisz
```

```
Weisz
Weiss
Veisz
Veiss
```

It needs Python 3 and nothing else. The list is a set of ideas for the search box. It is not proof that two names are the same family.

## Step 4: Search the free websites

| Website | What you can find there |
| --- | --- |
| [FamilySearch](https://www.familysearch.org) | Scanned register books from Hungary. Free account needed. |
| [JewishGen](https://www.jewishgen.org) | The Hungary Database: births, marriages, deaths and census lists of Jewish families. Free account needed. |
| [Hungaricana](https://hungaricana.hu) | Old Hungarian maps, address books and archive documents. |
| [Yad Vashem](https://www.yadvashem.org) | The Central Database of Shoah Victims' Names. |
| [Arolsen Archives](https://collections.arolsen-archives.org) | Documents about people persecuted by Nazi Germany. |
| [USHMM](https://www.ushmm.org) | The Holocaust Survivors and Victims Database. |
| [DEGOB](http://www.degob.org) | Testimonies of Hungarian Jewish survivors, written down in 1945 and 1946. |

How to search:

1. Search for one person at a time.
2. Start with the family name and the town.
3. Found nothing? Try another spelling from step 3.
4. Still nothing? Try the other name of the town from step 2.

Good to know: the state started to register births, marriages and deaths on 1 October 1895. Older records are in the books of the religious community, such as the church or the synagogue.

## Step 5: Read the record

- **The family name comes first.** "Kovács János" is János from the Kovács family.
- **A married woman** is often written with her husband's name and "né" at the end. "Kovács Jánosné" means "the wife of János Kovács". Her own name comes after "szül." (born): "Kovács Jánosné szül. Nagy Mária".
- **Dates** are written year, month, day. "1923. május 14." is 14 May 1923. The month can also be a Roman number: "1923. V. 14.".
- **Old spelling** uses "cz" where today there is "c". "Miskolcz" is Miskolc.

A second small program reads a Hungarian date for you:

```
python3 read_date.py "1923. május 14."
```

```
14 May 1923
```

The words you will see most often are in [GLOSSARY.md](GLOSSARY.md).

## Step 6: Write down where you found each fact

For every fact, write who it is about, what it says, where you found it and on which day.

Use the table in [templates/source_log.csv](templates/source_log.csv). It opens in Excel or Google Sheets.

Sometimes two records do not agree. Keep both. Write which one you believe and why. Do not delete the other one.

## Step 7: Ask an archive

Not everything is online. If you cannot find a record, write a short letter to the archive or to the registry office of the town.

A ready letter in English and in Hungarian is in [templates/archive_letter.md](templates/archive_letter.md).

## Files

| File | What it is |
| --- | --- |
| `name_variants.py` | Prints other spellings of a name. |
| `read_date.py` | Reads a Hungarian date and prints it in English. |
| `test_name_variants.py`, `test_read_date.py` | Check that the programs work: `python3 -m unittest`. |
| `GLOSSARY.md` | Hungarian words from old records, with English meaning. |
| `templates/source_log.csv` | Empty table for writing down your sources. |
| `templates/archive_letter.md` | Letter to an archive, in English and Hungarian. |

## תקציר בעברית

<div dir="rtl">

מדריך פשוט מאוד למי שמתחיל לחפש שורשים משפחתיים בהונגריה.

1. **כותבים מה שיודעים:** שמות, עיירות ושנים, גם בערך.
2. **מוצאים את העיירה:** הגבולות השתנו אחרי 1920, ולעיירות רבות יש היום שם אחר במדינה אחרת.
3. **מנסים איותים אחרים:** התוכנית `name_variants.py` מציעה איותים נוספים לשם.
4. **מחפשים באתרים החינמיים** שבטבלה למעלה, אדם אחד בכל פעם.
5. **קוראים את הרשומה:** שם המשפחה בא ראשון, והתאריך נכתב שנה, חודש, יום. התוכנית `read_date.py` קוראת תאריך הונגרי.
6. **רושמים איפה מצאנו כל פרט**, בטבלה `templates/source_log.csv`.
7. **פונים לארכיון** בעזרת המכתב המוכן שב-`templates/archive_letter.md`.

</div>

## Help make it better

Found a mistake, or know a word or a spelling rule that is missing? Open an issue or a pull request.

## License

MIT. See [LICENSE](LICENSE). You may copy, change and share everything here.
