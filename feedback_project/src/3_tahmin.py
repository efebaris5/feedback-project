import pickle

print("="*70)
print("FEEDBACK TESPİT SİSTEMİ")
print("="*70)

# Model ve vectorizer'ı yükle
print("\n📦 Model yükleniyor...")

with open('models/vectorizer.pkl', 'rb') as f:
    vectorizer = pickle.load(f)
    
with open('models/model.pkl', 'rb') as f:
    model = pickle.load(f)

print("✅ Model başarıyla yüklendi!\n")


def feedback_tespit_et(yorum):
    """Bir yorumun feedback içerip içermediğini tahmin eder"""
    # Metni vektörize et
    yorum_vec = vectorizer.transform([yorum])
    
    # Tahmin yap
    tahmin = model.predict(yorum_vec)[0]
    olasilik = model.predict_proba(yorum_vec)[0]
    
    return {
        'yorum': yorum,
        'feedback_var_mi': bool(tahmin),
        'olasilik_yok': olasilik[0],
        'olasilik_var': olasilik[1],
        'guven': max(olasilik)
    }


# ===== KULLANIM ÖRNEKLERİ =====

if __name__ == "__main__":
    
    # Tek yorum testi
    print("="*70)
    print("TEK YORUM TESTİ")
    print("="*70)
    
    test_yorum = "Oyun çok güzel ama level tasarımı daha iyi olabilirdi"
    sonuc = feedback_tespit_et(test_yorum)
    
    print(f"\n📝 Yorum: \"{sonuc['yorum']}\"")
    print("-"*70)
    if sonuc['feedback_var_mi']:
        print(f"✅ SONUÇ: FEEDBACK VAR")
        print(f"📊 Güven Skoru: {sonuc['olasilik_var']:.1%}")
    else:
        print(f"❌ SONUÇ: Feedback YOK")
        print(f"📊 Güven Skoru: {sonuc['olasilik_yok']:.1%}")
    
    
    # Çoklu yorum testi
    print("\n\n" + "="*70)
    print("TOPLU YORUM TESTİ")
    print("="*70)
    
    yorumlar = [
        "Harika bir oyun",
        "Güzel ama optimizasyon kötü",
        "Çok beğendim teşekkürler",
        "Kaliteli ürün fakat kargo geç geldi",
        "Mükemmel tavsiye ederim",
        "İyi oyun ancak bug çok fazla",
        "Süper hızlı kargo",
        "Ürün güzel ama kullanım kılavuzu eksik"
    ]
    
    feedback_varlar = []
    feedback_yoklar = []
    
    for yorum in yorumlar:
        sonuc = feedback_tespit_et(yorum)
        
        if sonuc['feedback_var_mi']:
            feedback_varlar.append(sonuc)
        else:
            feedback_yoklar.append(sonuc)
    
    
    print("\n❌ FEEDBACK OLMAYAN YORUMLAR:")
    print("-"*70)
    for i, sonuc in enumerate(feedback_yoklar, 1):
        print(f"{i}. {sonuc['yorum']}")
        print(f"   Güven: {sonuc['olasilik_yok']:.1%}\n")
    
    print("\n✅ FEEDBACK İÇEREN YORUMLAR (ÜRÜN SAHİBİNE İLETİLECEK):")
    print("-"*70)
    for i, sonuc in enumerate(feedback_varlar, 1):
        print(f"{i}. {sonuc['yorum']}")
        print(f"   Güven: {sonuc['olasilik_var']:.1%}\n")
    
    
    print("="*70)
    print(f"📊 ÖZET:")
    print(f"  Toplam yorum: {len(yorumlar)}")
    print(f"  Feedback YOK: {len(feedback_yoklar)}")
    print(f"  Feedback VAR: {len(feedback_varlar)}")
    print("="*70)
    
    
    # Kendi yorumunuzu test edin
    print("\n\n" + "="*70)
    print("KENDİ YORUMUNUZU TEST EDİN")
    print("="*70)
    print("\nÇıkmak için 'q' yazın\n")
    
    while True:
        kullanici_yorumu = input("Bir yorum girin: ").strip()
        
        if kullanici_yorumu.lower() == 'q':
            print("\n👋 Program sonlandırıldı!")
            break
        
        if not kullanici_yorumu:
            print("❌ Lütfen bir yorum girin!\n")
            continue
        
        sonuc = feedback_tespit_et(kullanici_yorumu)
        
        print("-"*70)
        if sonuc['feedback_var_mi']:
            print(f"✅ FEEDBACK VAR - Ürün sahibine iletilecek!")
            print(f"📊 Güven: {sonuc['olasilik_var']:.1%}")
        else:
            print(f"❌ Feedback YOK - Sadece yorum")
            print(f"📊 Güven: {sonuc['olasilik_yok']:.1%}")
        print("-"*70)
        print()