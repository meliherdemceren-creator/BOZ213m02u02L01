word = input("Bulmak istediğiniz sözcüğü girin: ").upper()
strn = input("Aramak istediğiniz stringi girin: ").upper()

bulundu = True
start = 0

for ch in word:
    pos = strn.find(ch, start)
    if pos < 0:
        bulundu = False
        break
    start = pos + 1

if bulundu:
    print("Evet")
else:
    print("Hayır")
