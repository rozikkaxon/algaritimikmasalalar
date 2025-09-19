
# 1-masala
son = int(input("Sonni kiriting"))
if son > 0:
 print(f"{son} so# ni musbat son.")
elif son > 0:
    print("f{son} soni manfiy son.")
else:
    print("Son nolga teng.")
#


# 2-masala
a = int(input("1-sonni kiriting"))
b = int(input("2-sonni kiriting"))
if a > b:
    print("Eng katta son", a)
elif a < b:
    print("Eng katta son", b)
else:
    print("Sonlar teng")

# 3-masala
a = int(input("1-sonni kiriting"))
b = int(input("2-sonni kiriting"))
c = int(input("3-sonni kiriting"))


if a >b:
    print("Eng katta son", a)
elif a < b :
    print("Eng katta son", b)
elif a < c:
    print("Eng katta son" ,c)
elif a > c:
    print("eng katta son",a)
elif b < c:
    print("Eng katta son",c)
elif b > c:
    print("Eng katta son", b)
else:
    print("Sonlar teng")

# 4-masala
son = int(input("Sonni kiriting"))
if son % 2:
    print("Bu son juft")
else:
    print("Bu son toq")


# 5-masala
a = int(input("1-sonni kiriting"))
b = int(input("2-sonni kiriting"))
son = a + b
if son % 2:
    print("Yig'indi juft")
else:
    print("Yig'indi toq")