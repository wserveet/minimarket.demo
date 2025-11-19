import time

# --- Fayllar ---
with open("pin.txt", "r") as f:
    REAL_PIN = f.read().strip()

history = []
market = {
    "products": [
        {"id": 1001, "name": "T-shirt Siyah", "price": 50, "stock": 0},
        {"id": 1002, "name": "T-shirt Beyaz", "price": 45, "stock": 5},
        {"id": 1003, "name": "T-shirt Kırmızı", "price": 55, "stock": 5},
        {"id": 1004, "name": "T-shirt Mavi", "price": 60, "stock": 5},
        {"id": 1005, "name": "T-shirt Yeşil", "price": 50, "stock": 5},

        {"id": 2001, "name": "Pantolon Siyah", "price": 120, "stock": 5},
        {"id": 2002, "name": "Pantolon Mavi", "price": 130, "stock": 5},
        {"id": 2003, "name": "Pantolon Gri", "price": 125, "stock": 5},
        {"id": 2004, "name": "Pantolon Kahverengi", "price": 140, "stock": 5},
        {"id": 2005, "name": "Pantolon Lacivert", "price": 135, "stock": 5},

        {"id": 3001, "name": "Ayakkabı Siyah", "price": 200, "stock": 5},
        {"id": 3002, "name": "Ayakkabı Beyaz", "price": 210, "stock": 5},
        {"id": 3003, "name": "Ayakkabı Kahverengi", "price": 220, "stock": 5},
        {"id": 3004, "name": "Ayakkabı Kırmızı", "price": 230, "stock": 5},
        {"id": 3005, "name": "Ayakkabı Mavi", "price": 240, "stock": 5},
    ]
}

favorites = []
sebet = {}
deneme = 3


def slow(text, d=0.02):
    for c in text:
        print(c, end="", flush=True)
        time.sleep(d)
    print()


# --- PIN QAPI ---
while True:
    PIN = input("PIN daxil edin: ")
    if PIN == REAL_PIN:
        break
    deneme -= 1
    if deneme == 0:
        print("Hesab bloklandı!")
        exit()
    print(f"Yanlış PIN! Qalan cəhd: {deneme}")


# --- ƏSAS MENYU ---
while True:
    slow("\n--- Əsas Səhifə ---", 0.01)
    print("""
1) Kateqoriyalar
2) Səbət
3) Favoritlər
4) Tarixçə
5) Şifrəni dəyiş
0) Çıxış
""")

    sec = input("Seçim: ")

    # --- Kateqoriyalar ---
    if sec == "1":
        history.append("Kateqoriyalar")
        for p in market["products"]:
            print(f"ID:{p['id']} | {p['name']} | {p['price']} AZN | Stok:{p['stock']}")

        while True:
            kom = input("(B) Səbətə əlavə | (F) Favorit | (X) Geri: ").lower()
            if kom == "x":
                break

            try:
                pid = int(input("Məhsul ID: "))
            except:
                print("Yanlış ID!")
                continue

            product = next((p for p in market["products"] if p["id"] == pid), None)
            if not product:
                print("Məhsul tapılmadı.")
                continue

            if kom == "b":
                if product["stock"] > 0:
                    sebet[pid] = sebet.get(pid, 0) + 1
                    product["stock"] -= 1
                    print("Səbətə əlavə edildi.")
                else:
                    print("Stock yoxdur!")

            elif kom == "f":
                if pid not in favorites:
                    favorites.append(pid)
                    print("Favoritlərə əlavə edildi.")
                else:
                    print("Artıq favoritdədir.")

    # --- Səbət ---
    elif sec == "2":
        history.append("Səbət")
        print("\n--- Səbətiniz ---")
        if not sebet:
            print("Səbət boşdur.")
        else:
            for pid, q in sebet.items():
                prod = next(p for p in market["products"] if p["id"] == pid)
                print(f"{prod['name']} | Qiymət: {prod['price']} | Say: {q} | Ümumi: {prod['price'] * q}")

    # --- Favoritlər ---
    elif sec == "3":
        history.append("Favoritlər")
        print("\n--- Favoritlər ---")
        if not favorites:
            print("Boşdur.")
        else:
            for pid in favorites:
                prod = next(p for p in market["products"] if p["id"] == pid)
                print(f"{prod['name']} | {prod['price']} AZN")

    # --- Tarixçə ---
    elif sec == "4":
        print("\n--- Tarixçə ---")
        if not history:
            print("Tarixçə boşdur.")
        else:
            for h in history:
                print("-", h)

    # --- Şifrəni dəyiş ---
    elif sec == "5":
        old = input("Köhnə PIN: ")
        if old == REAL_PIN:
            new = input("Yeni PIN: ")
            with open("pin.txt", "w") as f:
                f.write(new)
            REAL_PIN = new
            print("PIN yeniləndi.")
        else:
            print("Yanlış PIN!")

    elif sec == "0":
        print("Çıxılır...")
        break

    else:
        print("Yanlış seçim!")
