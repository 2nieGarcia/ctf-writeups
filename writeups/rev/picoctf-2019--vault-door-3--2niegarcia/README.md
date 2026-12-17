---
title: vault-door-3
author: 2nieGarcia
date: 2026-12-09
event: picoctf-2019
difficulty: medium
points:
solved: upsolve
tags: [java, permutation]
---

# vault-door-3

> The password is shuffled into a buffer by four loops, then compared to a fixed string. Undo the shuffle to get the password.

## Challenge

A Java file, `VaultDoor3.java`, with a `checkPassword` method.

## Solve

`checkPassword` copies the 32 characters of my input into a buffer, in a different order for each of the four loops (straight, reversed, and every other character). The buffer is then compared to a hardcoded string.

The hardcoded string is the scrambled version, not the flag. To get the password I ran the same loops the other way: for each loop, put `buffer[i]` back at the position it was taken from.

Flag: `REDACTED`

## Lessons

- The string in the comparison is the output of the transform, not the answer.
- The last two loops share the second half: one fills the odd slots, the other the even slots. Check every loop's start, end and step.
