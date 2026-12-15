import os

ENTRY = '''Clean messy names, one spill (Google Sheets)
Paste in B2; raw names A2:A (header excluded):
=IFNA(LET(c,MAP(A2:A,LAMBDA(x,PROPER(TRIM(SUBSTITUTE(x,CHAR(160)," "))))),SORT(UNIQUE(FILTER(c,c<>"")))),"")
Normalizes spaces incl. nbsp, title-cases, drops blank/space-only rows, dedupes case/spacing variants, sorts A-Z; all-blank A -> blank B.
Example A2:A7 -> B2:B5
A: " bUDI  santoso "|"SITI RAHMA"|"Budi Santoso"|"   "|"ani wijaya"|"Zaki Ahmad"
B: Ani Wijaya | Budi Santoso | Siti Rahma | Zaki Ahmad
Use when: hundreds of CRM/mailing rows; no helper/fill-down, auto-updates. Unique sorted list-not if names must align row-by-row with adjacent emails.
Error checklist:
- #REF! spill blocked: clear B3:B.
- Look-alike duplicates: nbsp CHAR 160 (web/CRM) evades TRIM; formula converts it first.
- McDonald/PT ABC mangled by PROPER: paste as values, fix few (loses auto-update).
- Locale parse error: replace commas with semicolons.
- Numbers/dates turn to text: keep A names-only.
'''


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
