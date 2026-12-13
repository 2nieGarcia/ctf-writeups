---
title: GDB baby step 2
author: 2nieGarcia
date: 2026-12-13
event: picogym
difficulty: easy
points:
solved: upsolve
tags: [gdb, x86, registers]
---

# GDB baby step 2

> eax is computed in a loop this time. Let it run and read eax at the end.

## Challenge

A 64-bit ELF, `debugger0_b`. Same question: the value in `eax` at the end of `main`.

## Solve

This time `eax` is computed in a loop, so the final value is not written in the code. I didn't trace the loop. I set a breakpoint on the `ret` of `main`, ran it, and read `info registers eax`.

Flag: `REDACTED`

## Lessons

- Let the debugger do the math.
