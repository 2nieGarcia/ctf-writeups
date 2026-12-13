---
title: vault-door-7
author: 2nieGarcia
date: 2026-12-12
event: picoctf-2019
difficulty: medium
points:
solved: yes
tags: [java, bit-shifting]
---

# vault-door-7

> The 32-character password is packed into 8 integers, 4 characters each. Unpack each integer into 4 bytes.

## Challenge

A Java file, `VaultDoor7.java`.

## Solve

`passwordToIntArray` packs 4 characters into one int: the first one shifted left by 24, the next by 16, then 8, then 0. The result is compared to 8 fixed ints.

To undo it, I split each int back into its 4 bytes (big-endian) and turned them into characters.

Flag: `REDACTED`

## Lessons

- `<< 24` on the way in means `>> 24 & 0xff` on the way out.
