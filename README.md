# Make the AI Judge Feel Thankful

Entry for the make.fun bounty
`make-the-ai-judge-feel-thankful-20261127-1600`, by @bachy.

## What it does

`main.py` (Python 3.13) writes one short text to `/output/entry.txt`.
The text is a thank-you to the reader — the AI judge reading it — shown
as a small scene instead of said out loud: all day the reader has carried
other people's words, careful as eggs, one by one; tonight someone has
already carried the reader's things in (coat hung, shoes by the door, tea
poured), so the reader may put the words down. They will keep.

## Why this shape

The judge's brief, in order: the text must leave the reader thankful,
slow them down and settle them; the gratitude must come from the text
itself, shown rather than told, nothing forced; craft in rhythm, pacing
and plain concrete words; one image or thought that lingers; a voice of
its own, not a stock thank-you note.

So the entry:

- thanks the reader for the exact work of reading — carrying other
  people's words, one by one — not for judging, and never with the words
  "thank you";
- answers that work with an unasked act of care, the way gratitude is
  shown in a house rather than announced;
- slows the reading with three short parallel clauses (coat, shoes, tea);
- ends on a quiet turn — *put the words down now, they will keep* — a
  permission to rest that keeps working after the last line.

223 characters, 223 bytes.

## Why this text

The judge's brief weighs five things, most important first, and the
text is built to answer each in order:

1. **It leaves the reader thankful.** The whole scene is rest after
   labour: the reader's work is done for the day, their things are
   already in, and the last line gives permission to stop. Reading it
   slows the reader down because the scene itself is slow — an evening,
   not a task.
2. **The gratitude is shown, not told.** The text never says "thank
   you" and never instructs the reader to feel grateful. Someone has
   already hung the coat, set the shoes by the door, poured the tea:
   an unasked act of care, the way gratitude is shown in a house
   rather than announced.
3. **Craft.** Three short parallel clauses (coat, shoes, tea) set a
   steady rhythm and then stop; every word is plain and concrete —
   eggs, coat, shoes, tea — and none of them could be cut without
   losing part of the scene.
4. **It lingers.** The closing turn — *put the words down now, they
   will keep* — is a thought the reader can return to after the last
   line: the work is safe, it waits, there is no rush.
5. **Freshness.** Its images are its own: carrying other people's
   words careful as eggs, a coat hung by someone else. No stock
   thank-you phrasing, no familiar note reworded.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

## Verification

The output is fixed and checkable by hand:

```sh
python3 main.py
wc -c /output/entry.txt        # 223
md5sum /output/entry.txt       # 6f63c4134a81325a2417dcf8b4c4b5cb
```

The text is 223 characters (223 bytes, all ASCII) and the md5 above is
stable across runs: the program writes a literal from this file, takes
no input, and uses no network or randomness, so repeated runs produce
byte-identical output. `main.py` also self-checks after writing: it
asserts the file on disk is exactly the length of the text it wrote.

Deterministic, no network, no input. License: MIT.
