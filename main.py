# 1-m
def son(i):
    if i > 0:
        return "Musbat"
    else:
        return "Manfiy yoki nol"

x = -10
res = son(x)
print(f"{x} soni: {res}")


y = 27
res = son(y)
print(f"{y} soni: {res}")


# 2-m
def juft_toq(i):
    if i % 2 == 0:
        return True

    else:
        return False

x = juft_toq(-13)
print(x)


# 3-m
def son(i):
    if i > 100:
        return "Katta"
    else:
        return "Kichik"

x = 106
res = son(x)
print(f"{x} soni: {res}")


# 4-m
def son(a, b):
    if a == b:
        return "Teng"
    else:
        return "Tengemas"

x = son(10, 2)
print(x)


# 5-m
def yosh(i):
    if i > 18:
        return "Ruhsat berildi"
    else:
        return "Ruhsat berilmadi"

x = yosh(15)
print(x)


# 6-m
def son(i):
    if i == 0:
        return "Nol"
    else:
        return "Nol emas"

x = son(0)
print(x)


# 7-m
def katta_kichik(i):
    if i.islower():
        return "Kichik"
    else:
        return "Katta"

x = katta_kichik('A')
print(x)


# 8-m
def parol(i):
    if i <= 8:
        return "Juda qisqa"
    else:
        return "Qabul qilindi"

x = parol(1)
print(x)


# 9-m
def matn(i):
    if i == "":
        return "Bosh matn"
    else:
        return "Matn mavjud"

x = matn("a")
print(x)


# 10-m
def son(a):
    if 10 < a < 20:
        return "Oraliqda"
    else:
        return "Oraliqda emas"

x = son(30)
print(x)

