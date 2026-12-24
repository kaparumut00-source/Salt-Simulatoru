import hashlib
import os
import re
import json
from datetime import datetime

ogrenci_no = "250401037"
test_sayisi = int(ogrenci_no[-2:])

def salt_uret():
    return os.urandom(16).hex()

def hash_uret(parola, salt):
    birlesim = parola.encode("utf-8") + bytes.fromhex(salt)
    return hashlib.sha256(birlesim).hexdigest()

def dogrula(parola, salt, kayitli_hash):
    yeni_hash = hash_uret(parola, salt)
    return yeni_hash == kayitli_hash

print("=" * 45)
print("       SALT (TUZLAMA) SİMÜLATÖRÜ")
print("       Mustafa Umut Kapar")
print("       Öğrenci No:", ogrenci_no)
print("=" * 45)

parola = input("Test parolası giriniz: ")

while not parola.strip():
    parola = input("Parola boş veya yalnızca boşluklardan oluşamaz. Tekrar giriniz: ")

salt = salt_uret()
parola_hash = hash_uret(parola, salt)

print("\n--- OLUŞTURULAN DEĞERLER ---")
print("Salt:", salt)
print("SHA-256:", parola_hash)

print("\n--- PAROLA DOĞRULAMA ---")

girilen_parola = input("Parolayı tekrar giriniz: ")
girilen_salt = input("Salt değerini giriniz: ").strip()

sonuc = False
if not girilen_parola.strip():
    print("Doğrulama parolası boş bırakılamaz.")
elif not girilen_salt:
    print("Salt boş bırakılamaz.")
elif len(girilen_salt) != 32:
    print("Salt 32 karakter olmalıdır.")
elif not re.fullmatch("[0-9a-fA-F]+", girilen_salt):
    print("Salt yalnızca 0-9, a-f ve A-F karakterlerini içerebilir.")
else:
    sonuc = dogrula(girilen_parola, girilen_salt, parola_hash)

if sonuc:
    print("Doğrulama başarılı.")
else:
    print("Doğrulama başarısız.")

print("\n--- OTOMATİK DOĞRULAMA TESTLERİ ---")

dogru_test = dogrula(parola, salt, parola_hash)
yanlis_parola = dogrula(parola + "X", salt, parola_hash)

farkli_salt = salt_uret()

while farkli_salt == salt:
    farkli_salt = salt_uret()

yanlis_salt = dogrula(parola, farkli_salt, parola_hash)

testler = {
    "dogru_parola_kabul": dogru_test,
    "yanlis_parola_ret": not yanlis_parola,
    "yanlis_salt_ret": not yanlis_salt
}
basarili = sum(testler.values())
basari_yuzdesi = round(100 * basarili / len(testler), 2)

print("Doğru parola kabul edildi:", dogru_test)
print("Yanlış parola reddedildi:", not yanlis_parola)
print("Yanlış salt reddedildi:", not yanlis_salt)
print(f"Otomatik doğrulama başarısı: {basarili}/{len(testler)} (%{basari_yuzdesi})")

print("\n--- SALT FARKLILIK TESTİ ---")

salt_listesi = []
hash_listesi = []

for i in range(test_sayisi):
    test_salt = salt_uret()
    test_hash = hash_uret(parola, test_salt)

    salt_listesi.append(test_salt)
    hash_listesi.append(test_hash)

benzersiz_salt = len(set(salt_listesi))
benzersiz_hash = len(set(hash_listesi))

print("Toplam test sayısı:", test_sayisi)
print("Benzersiz salt sayısı:", benzersiz_salt)
print("Benzersiz hash sayısı:", benzersiz_hash)
print("Tekrarlanan salt:", test_sayisi - benzersiz_salt)
print("Tekrarlanan hash:", test_sayisi - benzersiz_hash)

bulgular = []

if benzersiz_salt == test_sayisi:
    bulgular.append({
        "bulgu": "Testlerde salt tekrarı görülmedi.",
        "severity": "Low",
        "öneri": "Rastgele salt üretimine devam edilmelidir."
    })
else:
    bulgular.append({
        "bulgu": "Tekrarlanan salt tespit edildi.",
        "severity": "High",
        "öneri": "Salt üretim yöntemi kontrol edilmelidir."
    })

if benzersiz_hash == test_sayisi:
    bulgular.append({
        "bulgu": "Tüm test hash değerleri farklıdır.",
        "severity": "Low",
        "öneri": "Her kayıt için yeni salt kullanılmalıdır."
    })
else:
    bulgular.append({
        "bulgu": "Tekrarlanan hash tespit edildi.",
        "severity": "High",
        "öneri": "Salt ve hash üretim işlemleri incelenmelidir."
    })

if basarili == len(testler):
    bulgular.append({
        "bulgu": "Otomatik doğrulama testleri başarılı.",
        "severity": "Low",
        "öneri": "Doğrulama testleri düzenli tekrarlanmalıdır."
    })
else:
    bulgular.append({
        "bulgu": "Doğrulama mekanizmasında hata bulundu.",
        "severity": "Critical",
        "öneri": "Doğrulama fonksiyonu düzeltilmelidir."
    })

rapor = {
    "proje": "Salt (Tuzlama) Simülatörü",
    "ogrenci": "Mustafa Umut Kapar",
    "ogrenci_no": ogrenci_no,
    "tarih": datetime.now().strftime("%d.%m.%Y %H:%M:%S"),
    "algoritma": "SHA-256",
    "salt_uzunlugu_bayt": 16,
    "salt": salt,
    "hash": parola_hash,
    "kullanici_dogrulama": sonuc,
    "dogrulama_testleri": testler,
    "dogrulama_basari_yuzdesi": basari_yuzdesi,
    "farklilik_testi": {
        "test_sayisi": test_sayisi,
        "benzersiz_salt": benzersiz_salt,
        "benzersiz_hash": benzersiz_hash,
        "tekrarlanan_salt": test_sayisi - benzersiz_salt,
        "tekrarlanan_hash": test_sayisi - benzersiz_hash
    },
    "bulgular": bulgular
}

with open("250401037_12_cikti.json", "w", encoding="utf-8") as dosya:
    json.dump(rapor, dosya, ensure_ascii=False, indent=4)

print("\n--- BULGULAR ---")

for bulgu in bulgular:
    print(bulgu["severity"], "-", bulgu["bulgu"])

print("\nRapor başarıyla 250401037_12_cikti.json dosyasına kaydedildi.")
print("=" * 45)
