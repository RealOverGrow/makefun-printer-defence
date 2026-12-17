# Build notes — The Printer's Defence ($2)
Slug: u-gentle-badger-68-the-printer-s-defence-f464cb25
Gate re-verified by curl text-only 2026-12-17: entry_fee null, entryFeeUsd null;
description: family-friendly plain English, no brands/links; judge weighs first
whether line is printer's own excuse, then funny/original/short/well-timed.
No explicit char gate in requirements JSON; assert 1-200 chars (safe cap).
Deadline 2026-12-17T01:05Z (08:05 WIB).

Candidates (first discarded per Lesson 7):
1. DISCARD: I work perfectly for test pages and jam only when your thesis is due in ten minutes, because panic is my favourite toner.
2. I printed 4,000 lunch menus without blinking, then ate page one of Daniel's custody filing and made him call his sister before releasing page two.
3. For six years every calm page took nine seconds; at 8:57 I chose Maya's wedding vows, chewed page one slowly, and hid page two in tray three.
4. I have fed 214 resignation letters to the shredder bin beside me, but I kept Priya's because she finally spelled the manager's name right.
5. Nine years, 11,000 lunch menus, zero jams — then Maya's vows arrived and I decided 'forever' could wait until her mother cried.
6. I printed the office party invitations in colour, then turned Sam's passport renewal grey because nobody looks that happy in a queue photo.
7. Every boarding pass for five years came out warm; I ate Lena's at 5:40 and spat it out when she promised to visit her father.
8. In nine years I printed 11,000 lunch menus flawlessly, then chose 8:57 on Maya's wedding morning to eat page one of her vows — 'forever' needed a pause — and spat it out when her mother cried.

Chosen: #8 (192 chars). Canonical grievance first (flawless until it matters),
machine chooses with intent against ONE named high-stakes thing (Maya's vows),
counted history (nine years / 11,000 menus), defence voice, last clause an
action (spat it out). No brief wording, no brands, family-friendly.
Delivery: main.py writes ONLY $OUTPUT_DIR/entry.txt (default /output),
gate-asserted; grep audit + read-only sandbox assert before report.
Title: Forever Needed a Pause
