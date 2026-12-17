---
title: crackme-py
author: 2nieGarcia
date: 2026-12-10
event: picoctf-2021
difficulty: easy
points:
solved: yes
tags: [python, rot47]
---

# crackme-py

> The script has an encoded secret and a decode function that is never called. Call it.

## Challenge

A Python script, `crackme.py`.

## Solve

The script defines `bezos_cc_secret` (an encoded string) and a `decode_secret()` function (a ROT47 style alphabet shift), but the main code only asks for two numbers and never decodes anything.

I called the decode function on the secret myself, and it printed the flag.

Flag: `REDACTED`

## Lessons

- Look for functions that are defined but never called.
