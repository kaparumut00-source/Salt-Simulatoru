# Salt (Tuzlama) Simülatörü

Aynı test parolasıyla farklı salt değerleri kullanıldığında SHA-256 çıktısının nasıl değiştiğini gösteren Python 3 ders projesi. Deney yerel dosyalarla izole Kali Linux ortamında çalışır. Ek paket gerekmez.

## Deneyi çalıştırma

Proje klasöründe terminal açın. Program her çalıştırmada `250401037_12_cikti.json` dosyasının üzerine yazar. Örneği saklamak için önce bir kopyasını alın.

```bash
if [ -f 250401037_12_cikti.json ]; then
    cp -n 250401037_12_cikti.json ornek_rapor.json
fi
python3 250401037_12.py
```

1. Ekranda görüneceği için yalnızca deneme amaçlı bir parola girin.
2. Aynı parolayı tekrar yazın. O çalıştırmada üretilen 32 karakterlik salt değerini kopyalayıp girin.
3. İlk salt değerini not edin. Programı aynı parolayla yeniden çalıştırın. Yeni salt farklıysa eski salt ile doğrulamanın başarısız olmasını bekleyin.

## Örnek denemeler

Her satır için programı yeniden çalıştırın. İlk parola olarak `Ankara37` girin. Güncel salt, o çalıştırmada ekranda görünen değerdir.

| İkinci parola | Girilen salt | Beklenen sonuç |
| --- | --- | --- |
| `Ankara37` | Güncel salt | Doğrulama başarılı |
| `Ankara38` | Güncel salt | Doğrulama başarısız |
| `Ankara37` | Güncel değerden farklı eski salt | Doğrulama başarısız |
| `Ankara37` | Boş giriş | Salt boş bırakılamaz uyarısı |
| `Ankara37` | `abc` | 32 karakter uyarısı |
| `Ankara37` | Güncel saltın ilk karakterini `G` ile değiştirin | Geçersiz karakter uyarısı |

## Sonuçları yorumlama

Program parolayı UTF-8 baytlarına dönüştürür, sonuna 16 rastgele bayt ekler ve SHA-256 özetini hesaplar. Doğrulamada girilen salt onaltılık gösterimden tekrar baytlara çevrilir. Hesaplanan özet o çalıştırmada oluşturulan özetle karşılaştırılır.

Öğrenci numarasının son iki hanesi deneme sayısını belirler. Örnek raporda 37 denemede 37 farklı salt ve 37 farklı özet görüldü. Bu sonuç yalnızca yapılan denemeler için geçerlidir.

| Alan | Anlamı |
| --- | --- |
| `kullanici_dogrulama` | Elle girilen parola ve salt eşleşti mi? |
| `yanlis_salt_ret` | Otomatik test yanlış salt değerini reddetti mi? |
| `yanlis_parola_ret` | Otomatik test yanlış parolayı reddetti mi? |

### Yanlış parola girildiğinde başarı yüzdesi neden %100 olabilir?

`kullanici_dogrulama` yalnızca elle yapılan denemeyi gösterir. `dogrulama_basari_yuzdesi` ise üç otomatik kontrolün kaçının geçtiğini ölçer. Program doğru parolayı kabul etmeli, yanlış parolayı ve yanlış saltı reddetmelidir. Yanlış parolanın reddedilmesi başarılı bir kontroldür.

Program geçen kontrol sayısını 100 ile çarpıp üçe böler. Üç kontrol de geçerse sonuç %100, ikisi geçerse %66,67 olur. Elle yapılan deneme ve 37 tekrarlı farklılık testi bu hesaba dahil edilmez.

Simülatör başarılı kontrolleri Low, tekrarları High, otomatik doğrulama hatasını Critical olarak sınıflandırır.

## İsteğe bağlı rapor kontrolü

```bash
python3 rapor_kontrol.py
```

Bu yardımcı araç test sayılarını, üç otomatik test sonucunu, başarı yüzdesinin tutarlılığını, önem derecelerini ve önerileri kontrol eder. Parolayı istemez ve özeti yeniden hesaplamaz. Ana simülatör tek başına çalışır.

Mavi takım eğitiminde bu deney, yanlış girdinin reddedilmesi ile doğrulama mekanizmasının hatalı çalışması arasındaki farkı göstermek için kullanılabilir. Proje eğitim amaçlıdır.
