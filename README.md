# Salt (Tuzlama) Simülatörü

Aynı test parolasıyla farklı salt değerleri kullanıldığında SHA-256 çıktısının nasıl değiştiğini gösteren Python 3 ders projesi. Deney yerel dosyalarla izole Kali Linux ortamında çalışır. Ek paket gerekmez.

## Deneyi çalıştırma

Proje klasöründe terminal açın. Program her çalıştırmada `250401037_12_cikti.json` dosyasının üzerine yazar. Örneği saklamak için önce bir kopyasını alın.

```bash
cp 250401037_12_cikti.json ornek_rapor.json
python3 250401037_12.py
```

1. Ekranda görüneceği için yalnızca deneme amaçlı bir parola girin.
2. Aynı parolayı tekrar yazın. O çalıştırmada üretilen 32 karakterlik salt değerini kopyalayıp girin.
3. İlk salt değerini not edin. Programı aynı parolayla yeniden çalıştırın. Yeni salt farklıysa eski salt ile doğrulamanın başarısız olmasını bekleyin.

## Sonuçları yorumlama

Program parolayı UTF-8 baytlarına dönüştürür, sonuna 16 rastgele bayt ekler ve SHA-256 özetini hesaplar. Doğrulamada girilen salt onaltılık gösterimden tekrar baytlara çevrilir. Hesaplanan özet o çalıştırmada oluşturulan özetle karşılaştırılır.

Öğrenci numarasının son iki hanesi deneme sayısını belirler. Örnek raporda 37 denemede 37 farklı salt ve 37 farklı özet görüldü. Bu sonuç yalnızca yapılan denemeler için geçerlidir.

| Alan | Anlamı |
| --- | --- |
| `kullanici_dogrulama` | Elle girilen parola ve salt eşleşti mi? |
| `yanlis_salt_ret` | Otomatik test yanlış salt değerini reddetti mi? |
| `yanlis_parola_ret` | Otomatik test yanlış parolayı reddetti mi? |

Eski salt girildiğinde ilk alan `false` olabilirken diğer iki alan `true` kalabilir. Otomatik testler kullanıcı girişinden bağımsız çalışır. Simülatör başarılı kontrolleri Low, tekrarları High, otomatik doğrulama hatasını Critical olarak sınıflandırır.

## İsteğe bağlı rapor kontrolü

```bash
python3 rapor_kontrol.py
```

Bu yardımcı araç test sayılarını, üç otomatik test sonucunu, önem derecelerini ve önerileri kontrol eder. Parolayı istemez ve özeti yeniden hesaplamaz. Ana simülatör tek başına çalışır.

Mavi takım eğitiminde bu deney, yanlış girdinin reddedilmesi ile doğrulama mekanizmasının hatalı çalışması arasındaki farkı göstermek için kullanılabilir. Proje eğitim amaçlıdır.
