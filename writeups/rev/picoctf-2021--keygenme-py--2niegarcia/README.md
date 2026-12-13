---
title: keygenme-py
author: 2nieGarcia
date: 2026-12-11
event: picoctf-2021
difficulty: medium
points:
solved: upsolve
tags: [python, sha256, keygen]
---

# keygenme-py

> The license key is a fixed prefix plus 8 characters taken from the SHA-256 of the username. Rebuild those 8 characters.

## Challenge

A Python "Arcane Calculator" with a license key check, `keygenme-trial.py`.

## Solve

`check_key` checks the key in two parts:

- a static part that is written in the source, with `xxxxxxxx` as a placeholder
- 8 dynamic characters, each one `hashlib.sha256(username_trial).hexdigest()[n]` for a list of indexes

I hashed the username from the source, picked the characters at the same indexes in the same order, and put them in place of the `xxxxxxxx`.

Gotcha: with a newer `cryptography` library, the program throws `InvalidToken` even with the right key. It worked with the system Python.

Flag: `REDACTED`

## Lessons

- My first idea was to comment out the check. That unlocks the program but does not give you the key. Ask what the check wants instead.
- Read the indexes carefully. They are not in order.
