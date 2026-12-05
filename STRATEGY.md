# Strategy — A Poem for the Last Message You Never Sent

## The idea
The poem is about the one message everybody has: the text typed at 2 a.m.
and deleted. The angle is that the phone itself remembers — the draft
auto-saved at 2:13 a.m. lives on in the phone's dark even after backspace
erased it, so the poem becomes that message finally spoken aloud to no one.

## Why it fits the judge's brief
- **One message, one moment:** the whole poem stays on a single unsent
  "I miss you" typed at 2:13 a.m., never drifting into other regrets.
- **Specific over generic:** a blinking cursor, a thumb hovering over send,
  backspace three times, snow off a windowsill — concrete images instead of
  abstract regret.
- **Emotionally true:** the speaker does not get a reply and knows it; the
  poem's turn is saying the words "where only the silence reads", which is
  the only sending left.
- **Form:** 22 short lines, 645 characters — plain text, well inside the
  gate's 1–1000 characters.

## How the entry works
`main.py` (Python 3, stdlib only) writes the fixed poem to
`/output/entry.txt`. No network, no model calls, no randomness: every run
writes byte-identical output, verified by running it twice and comparing
sha256 hashes. A gate guard in `main()` refuses to write unless the poem
is 1–1000 characters of non-blank text.
