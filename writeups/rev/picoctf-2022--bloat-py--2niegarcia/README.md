---
title: bloat.py
author: 2nieGarcia
date: 2026-12-13
event: picoctf-2022
difficulty: medium
points:
solved: yes
tags: [python, obfuscation]
---

# bloat.py

> The strings are hidden as index lookups into a character list. Print what they evaluate to and the password shows up.

## Challenge

An obfuscated Python script, `bloat.flag.py`, and an encrypted flag file.

## Solve

Every string in the script is built as `a[71]+a[64]+...` from one long character list, so nothing is readable.

I printed those expressions instead of letting the script use them. One of them is the password that the check compares against. Running the script with that password decrypts the flag.

Flag: `REDACTED`

## Lessons

- You don't have to understand all the obfuscation. Print the values the program builds.
