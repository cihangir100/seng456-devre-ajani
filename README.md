# SENG 456 - Otonom Devre Analizi Ajan Takımı

Bu proje, Elektrik-Elektronik Mühendisliği devre bileşenlerini otonom olarak analiz eden ve teknik dokümantasyon üreten bir Ajan Orkestrasyonu sistemidir.

## Özellikler
- **Plan Mode:** İşlem öncesinde analiz adımlarını sunar ve kullanıcı onayı ister.
- **Execution Mode:** Onay sonrası ajanlar devre analizini gerçekleştirir ve rapor üretir.
- **Slash Command:** `/devre-analiz` komutu ile tetiklenir.

## Çalıştırma
```bash
python main.py "LM741 Op-Amp"