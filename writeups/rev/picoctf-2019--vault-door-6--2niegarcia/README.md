---
title: vault-door-6
author: 2nieGarcia
date: 2026-12-12
event: picoctf-2019
difficulty: easy
points:
solved: yes
tags: [java, xor]
---

# vault-door-6

> Each byte is XORed with 0x55 and compared to an array. XOR the array with 0x55 again.

## Challenge

A Java file, `VaultDoor6.java`.

## Solve

`checkPassword` checks `(passBytes[i] ^ 0x55) == myBytes[i]`. XOR undoes itself, so `myBytes[i] ^ 0x55` gives back each password byte.

Flag: `REDACTED`

## Lessons

- XOR with the same key twice gives back the original.
