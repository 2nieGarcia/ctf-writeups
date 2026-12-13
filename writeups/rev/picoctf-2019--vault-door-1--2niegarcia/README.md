---
title: vault-door-1
author: 2nieGarcia
date: 2026-12-12
event: picoctf-2019
difficulty: easy
points:
solved: yes
tags: [java]
---

# vault-door-1

> Every character is checked on its own, by index, in random order. Sort them by index.

## Challenge

A Java file, `VaultDoor1.java`.

## Solve

`checkPassword` is a long list of `password.charAt(n) == 'x'` checks in mixed order. I wrote each character into slot `n` and read the result from slot 0 to the end.

Flag: `REDACTED`

## Lessons

- Let a script do the sorting instead of doing it by hand.
