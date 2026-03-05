import random

print("Meme Sözlüğüne Hoş Geldin!")
print("Anlamını öğrenmek istediğin kelimeyi yazabilirsin. Çıkmak için 'Q' yaz.\n")

meme_dict = {
    "LOL": "Komik bir şeye verilen tepki",
    "CRINGE": "Garip ya da utandırıcı bir şey",
    "ROFL": "Şakaya karşı aşırı gülme tepkisi",
    "SHEESH": "Şaşırma veya onaylamama ifadesi",
    "CREEPY": "Korkutucu veya ürkütücü",
    "AGGRO": "Agresifleşmek / sinirlenmek",
    "YEET": "Bir şeyi fırlatmak veya heyecanlı bir tepki",
    "FOMO": "Bir şeyi kaçırma korkusu",
    "SMH": "Başını sallayarak hayal kırıklığı göstermek",
    "BIG OOF": "Büyük hata veya talihsizlik",
    "IKR": "I know, right? - Aynı fikirdeyim",
    "BRUH": "Şaşkınlık veya hayal kırıklığı ifadesi",
    "POG": "Heyecan veya büyük sevinç ifadesi",
    "SIMP": "Aşırı ilgi gösteren kişi",
    "STAN": "Birini çok seven hayran",
    "DRIP": "Şık veya havalı giyim tarzı",
    "GOAT": "Greatest of All Time - En iyisi",
    "BASED": "Cesur ve özgün davranış",
    "CAP": "Yalan söylemek / yalan ifadesi",
    "NO CAP": "Gerçek / yalan değil",
    "VIBE": "Hissettiğin ruh hali veya enerji",
    "CHEUGY": "Moda ve trendden düşmüş şeyler",
    "REKT": "Mahvolmuş veya yenilmiş olmak",
    "THICC": "Dolgun, kaslı veya çekici görünüm",
    "SHOOK": "Şaşkın veya sarsılmış hissetmek",
    "SUS": "Şüpheli veya güvenilmez davranış",
    "YEETED": "Hızla fırlatılmış veya atılmış",
    "BAKA": "Japonca 'aptal' anlamında, mizahi kullanım",
    "FLEX": "Gösteriş yapmak, hava atmak",
    "TROLL": "İnsanları kışkırtan kişi",
    "LIT": "Çok eğlenceli veya heyecanlı",
    "SALTY": "Kızgın veya alıngan",
    "SPOOKY": "Korkutucu veya ürkütücü",
    "ZOMG": "OMG’nin abartılı versiyonu",
    "YEETIFY": "Bir şeyi hızla veya abartılı şekilde fırlatmak",
}

while True:
    word = input("Bir kelime yaz: ").strip().upper()  # boşlukları temizle ve büyük harfe çevir
    if word == "Q":
        print("Sözlükten çıkılıyor...")
        break
    elif word in meme_dict:
        print("Anlamı:", meme_dict[word])
    else:
        print("Bu kelime sözlükte yok.")
    
    # Rastgele kelime önerisi
    random_word = random.choice(list(meme_dict.keys()))
    print("Rastgele bir kelime öğrenmek ister misin? Örnek:", random_word)
    print()
