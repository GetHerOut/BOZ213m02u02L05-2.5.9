date = input("Doğum tarihinizi girin (şu formatta: YYYYMMDD veya YYYYDDMM, 8 basamaklı): ")

if len(date) != 8 or not date.isdecimal():
    print("Geçersiz doğum tarihi!")
else:
    while len(date) > 1:
        toplam = 0

        for rakam in date:
            toplam += int(rakam)

        date = str(toplam)

    print("Yaşam Rakamınız: " + date)
