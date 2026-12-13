---
title: FactCheck
author: 2nieGarcia
date: 2026-12-13
event: picoctf-2024
difficulty: medium
points:
solved: upsolve
tags: [c++, gdb, pwndbg]
---

# FactCheck

> The flag is built in memory piece by piece and never printed. Stop at the end of main and search memory for it.

## Challenge

A 64-bit ELF. `strings` shows only the first part of the flag.

## Solve

`main` starts with the partial flag, then appends characters one at a time, some behind `if` checks. The finished string is never printed.

Instead of working out every condition, I let it run:

1. In IDA, find the last call in `main` (the string destructor) and note its address from the status bar.
2. In pwndbg: `starti`, then `breakrva <offset>`, then `continue`.
3. `search picoCTF` finds the complete flag in memory.

Flag: `REDACTED`

## Lessons

- `breakrva` takes the offset IDA shows. `break *` takes a full runtime address. Mixing them up doubles the base.
- A breakpoint stops before its line runs, so break on the last call, before the string is freed.
