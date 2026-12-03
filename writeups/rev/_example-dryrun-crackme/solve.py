data = open('crackme', 'rb').read()
enc = data[0x2020:0x2020 + 0x22]           # table offset from Ghidra
print(''.join(chr(((b - i) & 0xff) ^ 0x37) for i, b in enumerate(enc)))
