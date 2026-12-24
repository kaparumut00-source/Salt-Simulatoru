import json
import sys

def raporu_kontrol_et(rapor):
    sayi = int(rapor["ogrenci_no"][-2:])
    test = rapor["farklilik_testi"]
    hatalar = []

    if test["test_sayisi"] != sayi:
        hatalar.append("Test sayısı öğrenci numarasına uymuyor.")

    for alan in ["salt", "hash"]:
        if test["benzersiz_" + alan] != sayi or test["tekrarlanan_" + alan] != 0:
            hatalar.append(alan + " sonuçlarını kontrol edin.")

    basarili = 0
    for ad in ["dogru_parola_kabul", "yanlis_parola_ret", "yanlis_salt_ret"]:
        if rapor["dogrulama_testleri"][ad] is not True:
            hatalar.append("Başarısız test: " + ad)
        else:
            basarili += 1

    if rapor["dogrulama_basari_yuzdesi"] != round(100 * basarili / 3, 2):
        hatalar.append("Başarı yüzdesi doğrulama sonuçlarıyla uyuşmuyor.")

    if not rapor["bulgular"]:
        hatalar.append("Bulgu listesi boş.")

    for bulgu in rapor["bulgular"]:
        if bulgu["severity"] not in ["Low", "Medium", "High", "Critical"]:
            hatalar.append("Geçersiz önem derecesi.")
        if not bulgu["öneri"].strip():
            hatalar.append("Öneri boş.")

    return hatalar

try:
    with open("250401037_12_cikti.json", encoding="utf-8") as dosya:
        rapor = json.load(dosya)
    hatalar = raporu_kontrol_et(rapor)
except (OSError, ValueError, KeyError, TypeError, AttributeError) as hata:
    sys.exit("Rapor okunamadı veya biçimi geçersiz: " + str(hata))

if hatalar:
    sys.exit("\n".join(hatalar))

print("Test sayıları, otomatik doğrulama sonuçları ve bulgu alanları uygun.")
