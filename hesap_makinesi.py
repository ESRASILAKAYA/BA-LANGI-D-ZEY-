# Basit Hesap Makinesi

print("=== HESAP MAKİNESİ ===")
print("Hoş Geldiniz!")
print()

# Birinci sayıyı al
sayi1 = float(input("Birinci sayıyı giriniz: "))

# İkinci sayıyı al
sayi2 = float(input("İkinci sayıyı giriniz: "))

# İşlem seçimi
print("\nLütfen işlem seçiniz:")
print("1. Toplama (+)")
print("2. Çıkarma (-)")
print("3. Çarpma (*)")
print("4. Bölme (/)")

islem = input("\nİşlem seçiniz (1/2/3/4): ")

# Hesaplama ve sonuç
if islem == "1":
    sonuc = sayi1 + sayi2
    print(f"\n{sayi1} + {sayi2} = {sonuc}")
elif islem == "2":
    sonuc = sayi1 - sayi2
    print(f"\n{sayi1} - {sayi2} = {sonuc}")
elif islem == "3":
    sonuc = sayi1 * sayi2
    print(f"\n{sayi1} * {sayi2} = {sonuc}")
elif islem == "4":
    if sayi2 != 0:
        sonuc = sayi1 / sayi2
        print(f"\n{sayi1} / {sayi2} = {sonuc}")
    else:
        print("\nHata: Bir sayı sıfıra bölünemez!")
else:
    print("\nHata: Geçersiz işlem  seçimi!")
