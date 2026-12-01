password = input("Parolni kiriting: ")

if password == "":
    print("Parol bo'sh bo'lishi mumkin emas!")
if not password == "" and len(password) > 20:
    print("Parol juda uzun!")
if not password == "" and len(password) >= 8 and len(password) <= 20:
    print("parolingiz qabul qilindi !")
if not password == "" and len(password) < 8:
    print("Parolingiz zaif !")