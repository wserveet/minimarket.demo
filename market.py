import time
#Motor
Durum = True
Durum_Proses = True
sifre=open("pin.txt","r")
c=sifre.read()
file=open("tarixce.txt","w")
def print_slow(text, delay=0.25):

    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()

#Market Funksiyalari




#Security
#PIN=3131
deneme=3





#Mehsullar
market = {
    "products": [
        # Tshirtler
        {"id": 1001, "name": "T-shirt Siyah", "price": 50, "stock": 0
         },
        {"id": 1002, "name": "T-shirt Beyaz", "price": 45, "stock": 5},
        {"id": 1003, "name": "T-shirt Kırmızı", "price": 55, "stock": 5},
        {"id": 1004, "name": "T-shirt Mavi", "price": 60, "stock": 5},
        {"id": 1005, "name": "T-shirt Yeşil", "price": 50, "stock": 5},

        # Pantolonlar
        {"id": 2001, "name": "Pantolon Siyah", "price": 120, "stock": 5},
        {"id": 2002, "name": "Pantolon Mavi", "price": 130, "stock": 5},
        {"id": 2003, "name": "Pantolon Gri", "price": 125, "stock": 5},
        {"id": 2004, "name": "Pantolon Kahverengi", "price": 140, "stock": 5},
        {"id": 2005, "name": "Pantolon Lacivert", "price": 135, "stock": 5},

        # Ayakkabılar
        {"id": 3001, "name": "Ayakkabı Siyah", "price": 200, "stock": 5},
        {"id": 3002, "name": "Ayakkabı Beyaz", "price": 210, "stock": 5},
        {"id": 3003, "name": "Ayakkabı Kahverengi", "price": 220, "stock": 5},
        {"id": 3004, "name": "Ayakkabı Kırmızı", "price": 230, "stock": 5},
        {"id": 3005, "name": "Ayakkabı Mavi", "price": 240, "stock": 5},
    ]
}

# Favoriler ve Sepet
favorites = []  # Ürün id'lerini tutacak
sebet = {}       # {product_id: quantity}


while Durum:
    PIN=input("PIN i daxil edin : " )
    if PIN == c :
        while Durum_Proses:
            print_slow("-------------------------------",delay=0.25)
            print("Əsas Səhifə")
            print("""                     1) Kateqoriyalar 
                    2) Səbətim (gözləyənlər) 
                    3) Favoritlərim 
                    4) Tarixçə 
                    5) Settings (şifrəni dəyiş) 
                    6) Balansımı göstər 
                    0) Çıxış """)
            #Prosesler
            proses=int(input("Proses i daxil edin : "))
            if proses == 1 :
                file.write("kateqoriyalar,")
                for product in market["products"]:
                    print(
                        f"ID: {product['id']} | Ürün: {product['name']} | Fiyat: {product['price']} | Stok: {product['stock']}")
                while True:
                    print("B--Sebete elave et | F--Favorilere elave et | X--Geri")
                    prosesM = input("Proses i daxil edin : ").lower()

                    if prosesM == "b":
                        print_slow("----Gözləyin----------", delay=0.2)
                        elave_et = int(input("Məhsulun ID'sini daxil edin : "))
                        urun = next((p for p in market["products"] if p["id"] == elave_et), None)

                        if urun:  # ürün bulunduysa
                            if urun["stock"] > 0:
                                sebet[elave_et] = sebet.get(elave_et, 0) + 1
                                urun["stock"] -= 1  # stoktan 1 düş
                                print(f"{urun['name']} səbətə əlavə olundu. Qalan stok: {urun['stock']}")
                            else:
                                print("Bu məhsul stokda yoxdur!")
                                continue
                        else:
                            print("Yanlış ID daxil etdiniz.")




                    elif prosesM == "f":
                        elave_et = int(input("Məhsulun ID'sini daxil edin : "))
                        if elave_et not in favorites:
                            favorites.append(elave_et)
                            print(f"{elave_et} ID-li məhsul favoritlərə əlavə olundu.")
                        else:
                            print("Bu məhsul artıq favoritlərdədir.")
                        continue


                    elif prosesM == "x":
                        print_slow("Əsas səhifəyə qayıdılır...", delay=0.25)
                        break
                    else:
                        print("Proses i düzgün daxil edin! Yenidən cəhd edin.")
            elif proses == 2 :
                file.write("Səbətiniz,")
                print("Səbətiniz:")
                if not sebet:
                    print("Səbətiniz boştur")
                else:
                    for product_id, quantity in sebet.items():
                        for product in market["products"]:
                            if product["id"] == product_id:
                                print(
                                    f"{product['name']} | Qiymət: {product['price']} | Say: {quantity} | Ümumi: {product['price'] * quantity}"
                                )
            elif proses == 3 :
                file.write("Favorileriniz")
                print(" Favorileriniz:")

                if not favorites:
                    print("Favorileriniz boş ")
                else:
                    for fav_id in favorites:
                        product = next((p for p in market["products"] if p["id"] == fav_id), None)
                        if product:
                            print(f"{product['name']} | Qiymət: {product['price']}")
                        else:
                            print(f"ID {fav_id} tapılmadı.")
            elif proses == 4 :
                print(" Tarixce ")

                s=file.read()
                print(s)
                # PINI BREAKDEN DUZELT
            elif proses == 5:
                file.write("pin deyisme")
                print("pininizi daxil edin:")
                oldpin=int(input("sifrenizi daxil edin"))
                if oldpin==PIN:

                    with open("pin.txt", "w") as c:
                        pass
                        newpin = int(input())
                        c.write(newpin)
                else:
                    break




















    else :
        deneme=deneme - 1
        if deneme == 0 :
            Durum = False