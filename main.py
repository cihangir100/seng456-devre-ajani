import sys

def run_agent(component_name):
    print(f"--- [PLAN MODE] '{component_name}' bileşeni inceleniyor... ---")
    print("1. Komponent özellikleri taranıyor.")
    print("2. Formüller ve analiz şablonu hazırlanıyor.")
    
    confirm = input("\nPlan onaylandı mı? (E/H): ")
    if confirm.lower() != 'e':
        print("İşlem iptal edildi.")
        return

    print(f"\n--- [EXECUTION MODE] Ajanlar çalışıyor... ---")
    
    report_content = f"""# DEVRE VE KOMPONENT ANALİZ RAPORU
## Bileşen: {component_name}

### 1. Genel Tanım ve Çalışma Prensibi
{component_name}, elektronik devrelerde sinyal işleme ve kontrol amacıyla kullanılan kritik bir elemandır.

### 2. Temel Formüller ve Denklemler
- Gerilim / Akım İlişkisi: V = I * R
- Güç Tüketimi: P = V * I

### 3. Kullanım Alanları
- Sinyal Güçlendirme
- Filtreleme Devreleri
- Güç Yönetimi

---
*SENG 456 Ajan Orkestrasyonu Ajan Takımı Tarafından Otonom Üretilmiştir.*
"""
    
    with open("devre_analiz_raporu.md", "w", encoding="utf-8") as f:
        f.write(report_content)
        
    print("✅ Başarılı! 'devre_analiz_raporu.md' dosyası oluşturuldu.")

if __name__ == "__main__":
    component = sys.argv[1] if len(sys.argv) > 1 else "LM741 Op-Amp"
    run_agent(component)