from random import randint

unincrypted = ""
for bit in range(8):
    unincrypted += str(randint(0, 1))
print(f"unincrypted: {unincrypted}")

pattern = input("Pattern: ")
incrypted = ""
key = ""
bit = 0

while bit < 8:
    if bit < 9 - len(pattern):
        for i in range(len(pattern)):
            if unincrypted[bit + i] != pattern[i]:
                break
        else:
            key += "1"
            bit += len(pattern)
            continue
    incrypted += unincrypted[bit]
    key += "0"
    bit += 1

print(f"incrypted: {incrypted}")
print(f"key: {key}")

decrypted = incrypted
for bit in range(len(key)):
    if key[bit] == "1":
        for i in range(bit - len(pattern), bit):
            if key[i] == "1":
                bit += 1
        decrypted = decrypted[:bit] + pattern + decrypted[bit:]

print(f"decrypted: {decrypted}")
print(f"succes: {decrypted == unincrypted}")