a = int(input("입력 진수 결정(2/8/10/16): "))
if a == 2:
    b=int(input("값: "),2)
if a == 8:
    b=int(input("값: "),8)
if a == 10:
    b=int(input("값: "),10)
if a== 16:
    b=int(input("값: "),16)

print("16진수=> ",hex(b))
print("10진수=> ",b)
print("8진수=> ",oct(b))
print("2진수=> ",bin(b))