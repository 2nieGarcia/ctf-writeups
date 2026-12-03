# Contributing

## Rules

1. **Never publish a writeup for a CTF that is still running.** Wait for the official end. Breaking this can get the team disqualified.
2. **Redact flags:** `picoCTF{REDACTED}`. Many platforms forbid sharing them, and the writeup is about the method anyway.
3. **No large or dangerous files.** Keep attachments under 5 MB, and link to the challenge instead of uploading big binaries. Never commit malware samples.
4. **Write it in your own words.** Copying someone else's writeup teaches you nothing. Link the writeups that helped you under References.
5. **Upsolves count.** A challenge you finished after the event, or after reading hints, is still worth writing up. Mark it `solved: upsolve`.

## Steps

1. Pick the folder by category: `rev`, `pwn`, `web`, `crypto`, `forensics` or `misc`.
2. Create a folder named `<event>--<challenge>--<author>`:
   - lowercase
   - hyphens, no spaces
   - example: `writeups/pwn/picoctf-2024--heap-0--jdelacruz/`
   - Two people can write up the same challenge, because the author is part of the name.
3. Inside it, create `README.md` from [templates/writeup.md](templates/writeup.md). Fill in the frontmatter:
   - use the same `author` every time (your GitHub username)
   - `date` is the day you solved it, as `YYYY-MM-DD`
4. Everything else for this writeup goes in the **same folder**:
   - **Screenshots:** in Obsidian, paste with Ctrl+V; the image is saved next to the writeup and linked for you. In any other editor, save the image in the folder and link it as `![](1-ghidra.png)`.
   - **Solve scripts:** `solve.py`, `exploit.py`. Link them from the writeup.
   - **Small challenge files** (under 5 MB): binaries, source, pcaps.
5. Run `python scripts/build_index.py`. It rebuilds `INDEX.md` and lists any missing fields.
6. Commit on a branch, then open a pull request. One teammate reviews and merges it.

## What a good writeup has

- **Triage:** what `file`, `checksec`, `strings` or the first look told you.
- **The idea:** what the bug or trick is, in plain words, before any code.
- **Solve:** the steps or script, with comments on the lines that matter.
- **Lessons:** what you'd do faster next time. This is the part teammates learn from most.

See [writeups/rev/_example-dryrun-crackme/](writeups/rev/_example-dryrun-crackme/README.md). Folders starting with `_` are examples and are left out of the index.
