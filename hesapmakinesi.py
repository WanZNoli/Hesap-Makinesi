
def topla(a, b):
    return a + b

def cikar(a, b):
    return a - b

def carp(a, b):
    return a * b

def bol(a, b):
    if b == 0:
        raise ValueError("Bir sayı sıfıra bölünemez.")
    return a / b

ISLEMLER = {"+": topla, "-": cikar, "*": carp, "/": bol}

def sayi_al(mesaj):
    """Geçerli bir sayı girilene kadar tekrar sorar."""
    while True:
        try:
            return float(input(mesaj).replace(",", "."))
        except ValueError:
            print("Lütfen geçerli bir sayı girin.")

def main():
    gecmis = []  # Liste: yapılan işlemleri sırayla saklar.

    while True:
        secim = input("\nİşlem (+ - * /), g: geçmiş, q: çıkış > ").strip().lower()

        if secim == "q":
            print("Görüşmek üzere!")
            break

        if secim == "g":
            print("\n".join(gecmis) if gecmis else "Henüz işlem yok.")
            continue

        if secim not in ISLEMLER:
            print("Geçersiz seçim.")
            continue

        a = sayi_al("1. sayı: ")
        b = sayi_al("2. sayı: ")

        try:
            sonuc = ISLEMLER[secim](a, b)
        except ValueError as hata:
            print(hata)
            continue

        kayit = f"{a:g} {secim} {b:g} = {sonuc:g}"
        print(kayit)
        gecmis.append(kayit)
if __name__ == "__main__":
    main()