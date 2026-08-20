# DETAYLI DEVRE VE KOMPONENT ANALİZ RAPORU
## Bileşen: LM741 Op-Amp

---

### 1. Genel Tanım ve Dahili Mimari
LM741 Op-Amp, yüksek kazançlı, doğru akım (DC) kuplajlı, diferansiyel girişli ve tek çıkışlı bir operasyonel yükselteçtir (Op-Amp). Temel amacı zayıf analog sinyalleri yükseltmek, matematiksel işlemleri gerçekleştirmek ve filtreleme yapmaktır.

#### 1.1. Entegre Pin Konfigürasyonu (DIP-8 Package)
![LM741 Pinout](https://upload.wikimedia.org/wikipedia/commons/thumb/d/d3/Opamp_pinout.svg/320px-Opamp_pinout.svg.png)

---

### 2. Elektriksel Karakteristik ve Parametre Tablosu

| Parametre | Sembol | Tipik Değer | Birim |
| :--- | :--- | :--- | :--- |
| Besleme Gerilimi | V_S | ±15 | V |
| Açık Döngü Kazancı (Open-Loop Gain) | A_VD | 200,000 | V/V (100 dB) |
| Giriş Empedansı | R_in | 2 | MΩ |
| Çıkış Empedansı | R_out | 75 | Ω |
| Slew Rate (Yükselme Hızı) | SR | 0.5 | V/μs |
| Bant Genişliği (Unity Gain Bandwidth) | BW | 1 | MHz |

---

### 3. Matematiksel Model ve Transfer Fonksiyonları

#### 3.1. İdeal Op-Amp Varsayımları
- Giriş Akımları: I_in+ = I_in- = 0
- Gerilim Eşitliği: V+ = V- (Sanal Kısa Devre / Virtual Ground)

#### 3.2. Temel Devre Konfigürasyonları

* **Eviren Yükselteç (Inverting Amplifier):**
  V_out = - (R_f / R_in) * V_in

* **Evirmeyen Yükselteç (Non-Inverting Amplifier):**
  V_out = (1 + R_f / R_1) * V_in

---

### 4. Şematik Devre Sembolü
![Op-Amp Symbol](https://upload.wikimedia.org/wikipedia/commons/thumb/0/03/Op-amp_symbol.svg/320px-Op-amp_symbol.svg.png)

---

### 5. Mühendislik Değerlendirmesi ve Kullanım Limitleri
- **Doyum (Saturation):** Çıkış gerilimi besleme voltajlarını (V+ ve V-) aşamaz.
- **Slew Rate Sınırlaması:** Yüksek frekanslı büyük genlikli sinyallerde bozulma (distortion) oluşur.
- **Kullanım Alanları:** Analog filtreler, comparator (karşılaştırıcı), aktif doğrultucular ve enstrümantasyon yükselteçleri.

---
*SENG 456 Ajan Orkestrasyonu Ajan Takımı Tarafından Otonom Üretilmiştir.*
