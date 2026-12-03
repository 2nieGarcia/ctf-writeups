<h1 align="center">🏛️ The Writeup Palace</h1>

<p align="center">
  <b>Every solve, written down. Every teammate, learning from it.</b><br>
  <sub>The team's private library of CTF writeups: practice, prove it, pass it on.</sub>
</p>

<p align="center">
  <img alt="rev" src="https://img.shields.io/badge/rev-reverse%20engineering-8A2BE2?style=for-the-badge">
  <img alt="pwn" src="https://img.shields.io/badge/pwn-binary%20exploitation-E0115F?style=for-the-badge">
  <img alt="web" src="https://img.shields.io/badge/web-1E90FF?style=for-the-badge">
  <img alt="crypto" src="https://img.shields.io/badge/crypto-FFB300?style=for-the-badge">
  <img alt="forensics" src="https://img.shields.io/badge/forensics-00A86B?style=for-the-badge">
  <img alt="misc" src="https://img.shields.io/badge/misc-708090?style=for-the-badge">
</p>

<p align="center">
  <a href="INDEX.md"><b>📚 Browse the index</b></a> ·
  <a href="CONTRIBUTING.md"><b>✍️ Write one</b></a> ·
  <a href="templates/writeup.md"><b>📄 Template</b></a>
</p>

---

## 🗺️ The wings

| | Category | What lives here |
|:-:|---|---|
| 🧩 | [`rev`](writeups/rev) | crackmes, keygens, obfuscation, VMs |
| 💥 | [`pwn`](writeups/pwn) | stack, ROP, format strings, heap |
| 🌐 | [`web`](writeups/web) | injection, auth bypass, SSRF, deserialization |
| 🔐 | [`crypto`](writeups/crypto) | classical ciphers, RSA, XOR, bad randomness |
| 🔎 | [`forensics`](writeups/forensics) | pcaps, memory dumps, stego, disk images |
| 🎲 | [`misc`](writeups/misc) | OSINT, jails, everything else |

## 🏆 Who's showing up

[**INDEX.md**](INDEX.md) keeps the leaderboard: writeups per person, how many in the last 7 days, and each person's latest. Git keeps the receipts:

```bash
git shortlog -sn -- writeups/
```

## ✍️ Add a writeup in 4 steps

1. **Make a folder:** `writeups/<category>/<event>--<challenge>--<you>/`
2. **Write** `README.md` inside it from [`templates/writeup.md`](templates/writeup.md). Screenshots and `solve.py` go in the same folder.
3. **Rebuild the index:** `python scripts/build_index.py`
4. **Open a pull request.** A teammate reviews it and merges it.

```
writeups/pwn/picoctf-2024--heap-0--jdelacruz/
├── README.md        ← the writeup
├── 1-ghidra.png     ← screenshots
└── solve.py         ← solve script
```

Full rules are in [CONTRIBUTING.md](CONTRIBUTING.md).

> [!WARNING]
> **Never post a writeup for a CTF that is still running.** Always redact flags: `picoCTF{REDACTED}`. One leak can get the team disqualified.

## 🪟 Two ways in

| Obsidian | GitHub / any editor |
|---|---|
| Clone, then **Open folder as vault**. Links, templates and paste-to-folder screenshots are already configured. | Start at [INDEX.md](INDEX.md) and click through. Everything is plain Markdown. |

<details>
<summary><b>Obsidian settings shipped in this repo</b></summary>

- Markdown links, not wikilinks, so links work on GitHub too.
- Pasted images are saved in the writeup's own folder.
- Insert Template reads from `templates/`.
- Your personal workspace and plugins are gitignored. Only `app.json` and `templates.json` are shared.

</details>

---

<p align="center"><sub>Maintained by Antonio B. Garcia Jr. · Private repo, team members only</sub></p>
