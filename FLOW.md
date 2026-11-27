# FLOW.md — One Line of Earned Pride (v3)

1. `python3 main.py` runs the entry program (Python 3, standard library only, no network).
2. The program validates the single entry line against the gate in `competition.yaml`:
   - UTF-8 text, 1–240 characters (this entry: 136);
   - not only white space;
   - a single line — no embedded newline.
3. It writes the exact line to `/output/entry.txt` (no trailing newline) and prints the character count and SHA-256.
4. The sealed scorer gates `/output/entry.txt`; a valid entry goes before the house judge, which compares entries two at a time on genuine earned pride, a concrete scene, pride earned inside the line, landing in one read, and freshness.
