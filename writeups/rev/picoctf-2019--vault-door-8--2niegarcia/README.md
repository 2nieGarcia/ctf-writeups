---
title: vault-door-8
author: 2nieGarcia
date: 2026-12-13
event: picoctf-2019
difficulty: medium
points:
solved: upsolve
tags: [java, bit-manipulation]
---

# vault-door-8

> Each character has pairs of its bits swapped in a fixed order. Run the swaps in reverse order.

## Challenge

A Java file, `VaultDoor8.java`, formatted badly on purpose.

## Solve

After reformatting the source, `scramble` runs a series of `switchBits(c, p1, p2)` calls on every character, then compares the result with an expected byte array.

Each swap undoes itself, but the order matters. I applied the same swaps to the expected bytes in reverse order, which gave back the password.

I read a writeup for this one, so it is marked as an upsolve.

Flag: `REDACTED`

## Lessons

- Reformat ugly code before reading it.
- Skip commented-out lines when copying the steps.
