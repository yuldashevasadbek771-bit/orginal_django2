

def kitob_qoshish():
    id_raqam = input("kitob ID: ")
    nom = input("kitob nomi: ")
    muallif = input("muallif: ")
    narx = int(input("narxi: "))
    kitoblar.append({
        "id": id_raqam,
        "nom": nom,
        "muallif": muallif,
        "narx": narx
    })
    print("kitob qo'shildi")
    admin_panel()
def kitob_royhati():
    if len(kitoblar) == 0:
        print("Kitoblar yo'q")
    else:
        print("=== KITOBLAR RO'YHATI ===")
        for i in range(len(kitoblar)):
            print(f"{i+1} | {kitoblar[i]['nom']} | {kitoblar[i]['narx']} | {kitoblar[i]['muallif']} | {kitoblar[i]['id']}")
    admin_panel()
def kitob_ochirish():
    if len(kitoblar) == 0:
        print("kitoblar yo'q")
    else:
        id_qidir = input("o'chirmoqchi bo'lgan kitob id sini kiriting: ")
        topildi = False
        for k in kitoblar:
            if k["id"] == id_qidir:
                kitoblar.remove(k)
                print("kitob o'chirildi")
                topildi = True
                break
        if topildi == False:
            print("id topilmadi")
    admin_panel()
def kitob_tahrirlash():
    if len(kitoblar) > 0:
        index = int(input("Tahrirlash uchun id  kiriting: "))
        yangi_id = input("Yangi ID: ")
        yangi_nom = input("Yangi nom: ")
        yangi_muallif = input("Yangi muallif: ")
        yangi_narx = int(input("Yangi narx: "))
        kitoblar[index-1]["id"] = yangi_id
        kitoblar[index-1]["nom"] = yangi_nom
        kitoblar[index-1]["muallif"] = yangi_muallif
        kitoblar[index-1]["narx"] = yangi_narx
        print("Kitob yangilandi")
    admin_panel()
def kitob_qidirish():
    print("""=== KITOB SEACHR===""")
    qidir = input("qidirish uchun harf yoki so'z kiriting: ")
    topildi = False
    for k in kitoblar:
        if qidir.lower() in k["nom"].lower():
            print(f"""
id: {k['id']}
nom: {k['nom']}
muallif: {k['muallif']}
narx: {k['narx']} so'm
""")
    topildi = True
    if topildi == False:
        print("kitob topilmadi")
    admin_panel()
def admin_registration():
    global admin
    print("=== ADMIN REGISTRATION ===")
    yangi_login = input("yangi login: ")
    yangi_parol = input("yangi parol: ")
    admin["login"] = yangi_login
    admin["parol"] = yangi_parol
    print("admin saqlandi")
    admin_panel()
def admin_panel():
    global admin
    login = input("login kiriting: ")
    parol = input("parol kiriting: ")

    if admin == {}:
        print("admin mavjud emas")
        admin_registration()
    elif login == admin["login"] and parol == admin["parol"]:
            print("""
=== ADMIN PANEL ===
1. Kitob qo'shish
2. Kitob tahrirlash
3. Kitob o'chirish
4. Kitoblar ro'yhati
5. Kitob qidirish
6. Orqaga
""")
            tanlov = int(input("Tanlang (1-6): "))
            if tanlov == 1:
                kitob_qoshish()
            elif tanlov == 2:
                kitob_tahrirlash()
            elif tanlov == 3:
                kitob_ochirish()
            elif tanlov == 4:
                kitob_royhati()
            elif tanlov == 5:
                kitob_qidirish()
            elif tanlov == 6:
                asosiy_menu()
            else:
                print("noto'g'ri son kiritdingiz")
    else:
        print("login yoki parol xato")
        asosiy_menu()
def asosiy_menu():
        print("""
=== ASOSIY MENYU ===
1. Admin Panel
2. User Panel
3. Chiqish
""")
        tanlov = int(input("Tanlang (1-3): "))
        if tanlov == 1:
            admin_panel()
        elif tanlov == 2:
            user_panel()
        elif tanlov == 3:
            print("Dastur to'xtadi")
            exit()
        else:
            print("1 yoki 2,3 kiriting")
asosiy_menu()



def kitob_qoshish():
    id_raqam = input("kitob ID: ")
    nom = input("kitob nomi: ")
    muallif = input("muallif: ")
    narx = int(input("narxi: "))
    kitoblar.append({
        "id": id_raqam,
        "nom": nom,
        "muallif": muallif,
        "narx": narx
    })
    print("kitob qo'shildi")
    admin_panel()
def kitob_royhati():
    if len(kitoblar) == 0:
        print("Kitoblar yo'q")
    else:
        print("=== KITOBLAR RO'YHATI ===")
        for i in range(len(kitoblar)):
            print(f"{i+1} | {kitoblar[i]['nom']} | {kitoblar[i]['narx']} | {kitoblar[i]['muallif']} | {kitoblar[i]['id']}")
    admin_panel()
def kitob_ochirish():
    if len(kitoblar) == 0:
        print("kitoblar yo'q")
    else:
        id_qidir = input("o'chirmoqchi bo'lgan kitob id sini kiriting: ")
        topildi = False
        for k in kitoblar:
            if k["id"] == id_qidir:
                kitoblar.remove(k)
                print("kitob o'chirildi")
                topildi = True
                break
        if topildi == False:
            print("id topilmadi")
    admin_panel()
def kitob_tahrirlash():
    if len(kitoblar) > 0:
        index = int(input("Tahrirlash uchun id  kiriting: "))
        yangi_id = input("Yangi ID: ")
        yangi_nom = input("Yangi nom: ")
        yangi_muallif = input("Yangi muallif: ")
        yangi_narx = int(input("Yangi narx: "))
        kitoblar[index-1]["id"] = yangi_id
        kitoblar[index-1]["nom"] = yangi_nom
        kitoblar[index-1]["muallif"] = yangi_muallif
        kitoblar[index-1]["narx"] = yangi_narx
        print("Kitob yangilandi")
    admin_panel()
def kitob_qidirish():
    print("""=== KITOB SEACHR===""")
    qidir = input("qidirish uchun harf yoki so'z kiriting: ")
    topildi = False
    for k in kitoblar:
        if qidir.lower() in k["nom"].lower():
            print(f"""
id: {k['id']}
nom: {k['nom']}
muallif: {k['muallif']}
narx: {k['narx']} so'm
""")
    topildi = True
    if topildi == False:
        print("kitob topilmadi")
    admin_panel()
def admin_registration():
    global admin
    print("=== ADMIN REGISTRATION ===")
    yangi_login = input("yangi login: ")
    yangi_parol = input("yangi parol: ")
    admin["login"] = yangi_login
    admin["parol"] = yangi_parol
    print("admin saqlandi")
    admin_panel()
def admin_panel():
    global admin
    login = input("login kiriting: ")
    parol = input("parol kiriting: ")

    if admin == {}:
        print("admin mavjud emas")
        admin_registration()
    elif login == admin["login"] and parol == admin["parol"]:
            print("""
=== ADMIN PANEL ===
1. Kitob qo'shish
2. Kitob tahrirlash
3. Kitob o'chirish
4. Kitoblar ro'yhati
5. Kitob qidirish
6. Orqaga
""")
            tanlov = int(input("Tanlang (1-6): "))
            if tanlov == 1:
                kitob_qoshish()
            elif tanlov == 2:
                kitob_tahrirlash()
            elif tanlov == 3:
                kitob_ochirish()
            elif tanlov == 4:
                kitob_royhati()
            elif tanlov == 5:
                kitob_qidirish()
            elif tanlov == 6:
                asosiy_menu()
            else:
                print("noto'g'ri son kiritdingiz")
    else:
        print("login yoki parol xato")
        asosiy_menu()
def asosiy_menu():
        print("""
=== ASOSIY MENYU ===
1. Admin Panel
2. User Panel
3. Chiqish
""")
        tanlov = int(input("Tanlang (1-3): "))
        if tanlov == 1:
            admin_panel()
        elif tanlov == 2:
            user_panel()
        elif tanlov == 3:
            print("Dastur to'xtadi")
            exit()
        else:
            print("1 yoki 2,3 kiriting")
asosiy_menu()
