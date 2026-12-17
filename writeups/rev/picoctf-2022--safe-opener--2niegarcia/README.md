---
title: Safe Opener
author: 2nieGarcia
date: 2026-12-13
event: picoctf-2022
difficulty: easy
points:
solved: yes
tags: [java, base64]
---

# Safe Opener

> The key is Base64-encoded in the source. Decode it.

## Challenge

A Java file, `SafeOpener.java`.

## Solve

The program Base64-encodes my input and compares it with a fixed encoded key. Decoding that key from Base64 gives the password.

Flag: `REDACTED`

## Lessons

- Look at what the input gets compared to, then undo that one encoding.
