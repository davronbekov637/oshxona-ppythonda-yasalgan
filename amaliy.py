ovqatlar = {
    "Shashlik": 50,
    "Palov": 40,
    "Somsa": 115,
    "Mastava": 30,
    "Steyk": 25,
}

while True:
    menyu = f"""

   1) Shashlik -> Narx: 15000 so'm, Dona: {ovqatlar["Shashlik"]} -> bonus(choy  + non)
   2) Palov    -> Narx: 45000 so'm (porasi), Dona: {ovqatlar["Palov"]} -> bonus(salat + choy)
   3) Somsa    -> Narx: 10000 so'm, Dona: {ovqatlar["Somsa"]} -> bonus(sous  + choy)
   4) Mastava  -> Narx: 27000 so'm, Dona: {ovqatlar["Mastava"]} -> bonus(salat + choy + non)
   5) Steyk    -> Narx: 170000 so'm, Dona: {ovqatlar["Steyk"]} -> bonus(sous + 1l cola + non )
   0) chiqish
    """
    print(menyu)
    menyu_tanlash = int(input("Menyulardan birini tanlang: "))
    if menyu_tanlash == 1:
        menyu2 = int(input("Qancha sotib olmoqchisiz: "))
        if menyu2 > 0:
            if menyu2 <= ovqatlar["Shashlik"]:
                ovqatlar["Shashlik"] -= menyu2
                print(f"{menyu2} dona shashlik sotib olidingiz. Qoldiq -> {ovqatlar['Shashlik']} ta qoldi")
            else:
                print(f"Buncha miqdorda shashlik yoq! biz da faqat {ovqatlar['Shashlik']}")
        else:
            print("Miqdorni 0 dan katta son qilib kiriting!")
    elif menyu_tanlash == 2:
        menyu2 = int(input("Qancha sotib olmoqchisiz: "))
        if menyu2 > 0:

            if menyu2 <= ovqatlar["Palov"]:
                ovqatlar["Palov"] -= menyu2
                print(f"{menyu2} dona palov sotib olidingiz. Qoldiq -> {ovqatlar['Palov']} ta qoldi")


            else:
                print(f"Buncha miqdorda shashlik yoq! biz da faqat {ovqatlar['Palov']}")
        else:
            print("Miqdorni 0 dan katta son qilib kiriting!")
    elif menyu_tanlash == 3:
        menyu2 = int(input("Qancha sotib olmoqchisiz: "))
        if menyu2 > 0:
            if menyu2 <= ovqatlar["Somsa"]:
                ovqatlar["Somsa"] -= menyu2
                print(f"{menyu2} dona Somsa sotib olidingiz. Qoldiq -> {ovqatlar['Somsa']} ta qoldi")


            else:
                print(f"Buncha miqdorda Somsa yoq! biz da faqat {ovqatlar['Somsa']}")
        else:
            print("Miqdorni 0 dan katta son qilib kiriting!")
    elif menyu_tanlash == 4:
        menyu2 = int(input("Qancha sotib olmoqchisiz: "))
        if menyu2 > 0:
            if menyu2 <= ovqatlar["Mastava"]:
                ovqatlar["Mastava"] -= menyu2
                print(f"{menyu2} dona Mastava sotib olidingiz. Qoldiq -> {ovqatlar['Mastava']} ta qoldi")


            else:
                print(f"Buncha miqdorda Mastava yoq! biz da faqat {ovqatlar['Mastava']}")
        else:
            print("Miqdorni 0 dan katta son qilib kiriting!")
    elif menyu_tanlash == 5:
        menyu2 = int(input("Qancha sotib olmoqchisiz: "))
        if menyu2 > 0:
            if menyu2 <= ovqatlar["Steyk"]:
                ovqatlar["Steyk"] -= menyu2
                print(f"{menyu2} dona Steyk sotib olidingiz. Qoldiq -> {ovqatlar['Steyk']} ta qoldi")


            else:
                print(f"Buncha miqdorda Steyk yoq! biz da faqat {ovqatlar['Steyk']}")
        else:
            print("Miqdorni 0 dan katta son qilib kiriting!")
    elif menyu_tanlash == 0:
        print(menyu)
    else:
        print("Asosiy menyuga yonaltitldingiz!")