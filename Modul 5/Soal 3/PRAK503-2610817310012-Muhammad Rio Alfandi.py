def maksimal(a, b):
    if a > b:
        return a
    return b

def minimal(a, b):
    if a < b:
        return a
    return b

bilangan = int(input())
batas = 0
maks = -100000
minim = 100000

while batas < bilangan:
    for nilai in map(int, input().split()):
        if batas == 0:
            maks = minim = nilai
        else:
            maks = maksimal(maks, nilai)
            minim = minimal(minim, nilai)
        batas += 1

print(maks, minim)
