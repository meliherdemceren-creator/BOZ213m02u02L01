Date = input("Doğum tarihinizi girin (YYYYMMDD veya YYYYDDMM, 8 basamak): ")

if len(date) != 8 or not date.isdigit():
    print("Geçersiz tarih formatı.")
else:
    while len(date) > 1:
        the_sum = 0
        for dig in date:
            the_sum += int(dig)
        date = str(the_sum)

    print("Yaşam Bakımınız: " + date)
