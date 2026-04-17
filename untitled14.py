#1-misol
def RectPS(x1, y1, x2, y2):
    a = abs(x1 - x2)
    b = abs(y1 - y2)
    P = 2 * (a + b)
    S = a * b
    return P, S  # Ikkita qiymatni qaytaradi

# Ishlatish:
p1, s1 = RectPS(0, 0, 4, 3)
p2, s2 = RectPS(1, 1, 5, 6)

print(f"1-turtburchak: P={p1}, S={s1}")
print(f"2-turtburchak: P={p2}, S={s2}")
#2-misol
def DigitCountSum(n):
    s_soni = len(str(abs(n))) # Satrga o'girib sanash
    s_yigindisi = sum(int(digit) for digit in str(abs(n)))
    return s_soni, s_yigindisi

# a, b, c sonlari uchun:
for n in [123, 45, 9]:
    count, total = DigitCountSum(n)
    print(f"{n} sonida {count} ta raqam bor, yig'indisi: {total}")
#3-misol
def InvertDigit(n):
    # Sonni satrga o'girib, teskari qilib, yana songa aylantiramiz
    return int(str(n)[::-1])

# a, b, c sonlari uchun:
a, b, c = 123, 456, 789
print(f"Teskari: {InvertDigit(a)}, {InvertDigit(b)}, {InvertDigit(c)}")
#4-misol
def AddRightDigit(son, raqam):
    if 1 <= raqam <= 9:
        return int(str(son) + str(raqam))
    return son

# Ishlatish:
K = int(input("Sonni kiriting: "))
R = int(input("Raqamni kiriting (1-9): "))
print("Natija:", AddRightDigit(K, R))