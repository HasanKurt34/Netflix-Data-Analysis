# 🎬 Netflix Veri Analizi Dashboard

Netflix platformundaki içerikleri analiz eden interaktif web dashboard'u.

![Netflix Analysis](https://img.shields.io/badge/Netflix-Data%20Analysis-E50914?style=for-the-badge&logo=netflix&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![Chart.js](https://img.shields.io/badge/Chart.js-FF6384?style=for-the-badge&logo=chartdotjs&logoColor=white)

## 📊 Proje Hakkında

Bu proje, Kaggle'daki **Netflix Movies and TV Shows** veri setini kullanarak Netflix içeriklerini analiz eder ve görselleştirir.

### Analiz Soruları
- 🎬 **En çok içerik türü ne?** → Film %68.4 ile çoğunlukta
- 📈 **Hangi yıllarda artış var?** → 2015'ten itibaren büyük artış, 2019 zirve yılı
- 🌍 **Hangi ülkeler en çok içerik üretiyor?** → ABD, Hindistan, İngiltere
- 🎭 **En popüler türler hangileri?** → International Movies, Dramas, Comedies

## 🚀 Özellikler

- **6.234 gerçek Netflix verisi** (Kaggle dataset)
- **6 interaktif grafik** (Doughnut, Bar, Line, Polar Area)
- **Netflix temalı karanlık tasarım**
- **Animasyonlu sayaçlar ve geçişler**
- **Otomatik içgörü kartları**
- **Tam responsive tasarım**
- **Scroll-based reveal animasyonları**

## 🛠️ Kullanılan Teknolojiler

| Teknoloji | Kullanım |
|-----------|----------|
| HTML5 | Sayfa yapısı |
| CSS3 | Netflix teması, animasyonlar, responsive layout |
| JavaScript | Veri analizi, DOM manipülasyonu |
| Chart.js 4.4.1 | İnteraktif grafikler |
| Google Fonts (Inter) | Modern tipografi |

## 📁 Proje Yapısı

```
netflix-analysis/
├── index.html      # Ana sayfa
├── style.css       # Netflix temalı stiller
├── app.js          # Analiz motoru ve grafikler
├── data.js         # Netflix veri seti (6.234 kayıt)
├── .gitignore
└── README.md
```

## 🖥️ Kullanım

1. Projeyi klonlayın:
```bash
git clone https://github.com/KULLANICI_ADI/netflix-analysis.git
```

2. Bir HTTP sunucu başlatın:
```bash
python -m http.server 8080
```

3. Tarayıcıda açın:
```
http://localhost:8080
```

## 📊 Dashboard Bölümleri

- **KPI Kartları** — Film sayısı, Dizi sayısı, En yoğun yıl
- **Film vs Dizi Dağılımı** — Doughnut chart
- **Yıllara Göre İçerik Artışı** — Bar chart
- **En Popüler 10 Tür** — Horizontal bar chart
- **En Çok İçerik Üreten Ülkeler** — Horizontal bar chart
- **İçerik Yaş Sınıfı Dağılımı** — Polar area chart
- **Yıl Bazında Film vs Dizi Trendi** — Line chart
- **Önemli Bulgular** — Otomatik içgörü kartları

## 📝 Veri Kaynağı

[Netflix Movies and TV Shows - Kaggle](https://www.kaggle.com/datasets/shivamb/netflix-shows)

## 📄 Lisans

Bu proje eğitim amaçlıdır.
