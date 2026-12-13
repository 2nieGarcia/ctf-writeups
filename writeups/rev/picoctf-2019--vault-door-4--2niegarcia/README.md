---
title: vault-door-4
author: 2nieGarcia
date: 2026-12-12
event: picoctf-2019
difficulty: easy
points:
solved: yes
tags: [java, number-bases]
---

# vault-door-4

> The password bytes are written as a mix of decimal, hex, octal and character literals. Print them as characters.

## Challenge

A Java file, `VaultDoor4.java`.

## Solve

The input bytes are compared to the `myBytes` array, which mixes `106`, `0x55`, `0142` and `'a'` style values.

I pasted the array into a small Java program and printed each byte as a `char`, so Java read every literal for me.

Flag: `REDACTED`

## Lessons

- Reuse the program's own data and language when you can.
- In Java, a leading 0 means octal: `0142` is `0o142` in Python.
