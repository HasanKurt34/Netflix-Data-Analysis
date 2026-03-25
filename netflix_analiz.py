# ============================================
# Netflix Veri Analizi - Python (Pandas + Matplotlib + Seaborn)
# Kaynak: Kaggle Netflix Movies and TV Shows Dataset
# ============================================

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import seaborn as sns
import os

# ============================================
# 1. AYARLAR VE TEMA
# ============================================
# Netflix temalı renk paleti
NETFLIX_RED = '#E50914'
NETFLIX_DARK = '#141414'
NETFLIX_CARD = '#1f1f1f'
NETFLIX_TEXT = '#e5e5e5'
NETFLIX_MUTED = '#999999'

COLORS = ['#E50914', '#4fc3f7', '#66bb6a', '#ffa726', '#ab47bc',
          '#ec407a', '#26a69a', '#ef5350', '#5c6bc0', '#8d6e63']

# Matplotlib Netflix teması
plt.rcParams.update({
    'figure.facecolor': NETFLIX_DARK,
    'axes.facecolor': NETFLIX_CARD,
    'axes.edgecolor': '#333333',
    'axes.labelcolor': NETFLIX_TEXT,
    'text.color': NETFLIX_TEXT,
    'xtick.color': NETFLIX_MUTED,
    'ytick.color': NETFLIX_MUTED,
    'font.family': 'sans-serif',
    'font.size': 11,
    'axes.titlesize': 16,
    'axes.titleweight': 'bold',
    'figure.titlesize': 20,
    'figure.titleweight': 'bold',
    'grid.color': '#333333',
    'grid.alpha': 0.3,
})

# Çıktı klasörü
OUTPUT_DIR = 'grafikler'
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ============================================
# 2. VERİ YÜKLEME VE TEMİZLEME
# ============================================
print("=" * 60)
print("🎬 NETFLIX VERİ ANALİZİ")
print("=" * 60)

df = pd.read_csv('netflix_titles.csv')

print(f"\n📂 Veri seti yüklendi: {df.shape[0]} satır, {df.shape[1]} sütun")
print(f"\n📋 Sütunlar: {list(df.columns)}")

# Eksik veri analizi
print("\n" + "-" * 40)
print("🔍 EKSİK VERİ ANALİZİ")
print("-" * 40)
missing = df.isnull().sum()
missing_pct = (missing / len(df) * 100).round(1)
missing_df = pd.DataFrame({'Eksik': missing, 'Yüzde (%)': missing_pct})
print(missing_df[missing_df['Eksik'] > 0].to_string())

# Tarih sütununu dönüştür
df['date_added'] = pd.to_datetime(df['date_added'], format='mixed', errors='coerce')
df['year_added'] = df['date_added'].dt.year
df['month_added'] = df['date_added'].dt.month

# ============================================
# 3. TEMEL İSTATİSTİKLER
# ============================================
print("\n" + "=" * 60)
print("📊 TEMEL İSTATİSTİKLER")
print("=" * 60)

total = len(df)
movies = df[df['type'] == 'Movie']
shows = df[df['type'] == 'TV Show']
movie_count = len(movies)
show_count = len(shows)
movie_pct = round(movie_count / total * 100, 1)
show_pct = round(show_count / total * 100, 1)

print(f"\n🎯 Toplam İçerik    : {total:,}")
print(f"🎬 Film Sayısı      : {movie_count:,} (%{movie_pct})")
print(f"📺 Dizi Sayısı      : {show_count:,} (%{show_pct})")
print(f"🌍 Ülke Sayısı      : {df['country'].dropna().str.split(',').explode().str.strip().nunique()}")
print(f"🎭 Tür Sayısı       : {df['listed_in'].dropna().str.split(',').explode().str.strip().nunique()}")

# En yoğun yıl
year_counts = df['year_added'].dropna().value_counts().sort_index()
peak_year = year_counts.idxmax()
peak_count = year_counts.max()
print(f"🚀 En Yoğun Yıl     : {int(peak_year)} ({int(peak_count):,} içerik)")

# ============================================
# 4. GRAFİK 1: Film vs Dizi Dağılımı (Pie Chart)
# ============================================
print("\n📊 Grafikler oluşturuluyor...")

fig, ax = plt.subplots(figsize=(8, 8))
wedges, texts, autotexts = ax.pie(
    [movie_count, show_count],
    labels=['Film', 'Dizi'],
    colors=[NETFLIX_RED, '#4fc3f7'],
    autopct='%1.1f%%',
    startangle=90,
    explode=(0.03, 0.03),
    textprops={'fontsize': 14, 'fontweight': 'bold'},
    wedgeprops={'edgecolor': NETFLIX_DARK, 'linewidth': 3}
)
for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_fontsize(16)
    autotext.set_fontweight('bold')
ax.set_title('Film vs Dizi Dağılımı', pad=20, fontsize=18)
plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/01_film_vs_dizi.png', dpi=150, bbox_inches='tight')
plt.close()
print("  ✅ 01_film_vs_dizi.png")

# ============================================
# 5. GRAFİK 2: Yıllara Göre İçerik Artışı
# ============================================
fig, ax = plt.subplots(figsize=(14, 6))
year_data = year_counts.sort_index()
bars = ax.bar(
    year_data.index.astype(int),
    year_data.values,
    color=[plt.cm.Reds(0.4 + i / len(year_data) * 0.6) for i in range(len(year_data))],
    edgecolor=NETFLIX_RED,
    linewidth=0.5,
    width=0.7
)

# Her barın üzerine değer yaz
for bar, val in zip(bars, year_data.values):
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 15,
            f'{int(val)}', ha='center', va='bottom', fontsize=9, color=NETFLIX_TEXT)

ax.set_xlabel('Yıl', fontsize=13)
ax.set_ylabel('İçerik Sayısı', fontsize=13)
ax.set_title('Yıllara Göre Netflix İçerik Artışı', pad=15, fontsize=18)
ax.set_xticks(year_data.index.astype(int))
ax.set_xticklabels(year_data.index.astype(int).astype(str), rotation=45)
ax.grid(axis='y', alpha=0.2)
plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/02_yillik_artis.png', dpi=150, bbox_inches='tight')
plt.close()
print("  ✅ 02_yillik_artis.png")

# ============================================
# 6. GRAFİK 3: En Popüler 10 Tür
# ============================================
genres = df['listed_in'].dropna().str.split(',').explode().str.strip()
top_genres = genres.value_counts().head(10)

fig, ax = plt.subplots(figsize=(12, 7))
bars = ax.barh(
    top_genres.index[::-1],
    top_genres.values[::-1],
    color=COLORS[:10][::-1],
    edgecolor='none',
    height=0.6
)
for bar, val in zip(bars, top_genres.values[::-1]):
    ax.text(bar.get_width() + 10, bar.get_y() + bar.get_height() / 2,
            f'{val}', ha='left', va='center', fontsize=11, color=NETFLIX_TEXT)

ax.set_xlabel('İçerik Sayısı', fontsize=13)
ax.set_title('En Popüler 10 İçerik Türü', pad=15, fontsize=18)
ax.grid(axis='x', alpha=0.2)
plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/03_top_turler.png', dpi=150, bbox_inches='tight')
plt.close()
print("  ✅ 03_top_turler.png")

# ============================================
# 7. GRAFİK 4: En Çok İçerik Üreten 10 Ülke
# ============================================
countries = df['country'].dropna().str.split(',').explode().str.strip()
top_countries = countries.value_counts().head(10)

fig, ax = plt.subplots(figsize=(12, 7))
bars = ax.barh(
    top_countries.index[::-1],
    top_countries.values[::-1],
    color=COLORS[:10][::-1],
    edgecolor='none',
    height=0.6
)
for bar, val in zip(bars, top_countries.values[::-1]):
    ax.text(bar.get_width() + 10, bar.get_y() + bar.get_height() / 2,
            f'{val}', ha='left', va='center', fontsize=11, color=NETFLIX_TEXT)

ax.set_xlabel('İçerik Sayısı', fontsize=13)
ax.set_title('En Çok İçerik Üreten 10 Ülke', pad=15, fontsize=18)
ax.grid(axis='x', alpha=0.2)
plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/04_top_ulkeler.png', dpi=150, bbox_inches='tight')
plt.close()
print("  ✅ 04_top_ulkeler.png")

# ============================================
# 8. GRAFİK 5: Yıl Bazında Film vs Dizi Trendi
# ============================================
yearly_type = df.groupby(['year_added', 'type']).size().unstack(fill_value=0)

fig, ax = plt.subplots(figsize=(14, 6))
if 'Movie' in yearly_type.columns:
    ax.plot(yearly_type.index, yearly_type['Movie'], color=NETFLIX_RED,
            linewidth=3, marker='o', markersize=6, label='Film', zorder=3)
    ax.fill_between(yearly_type.index, yearly_type['Movie'], alpha=0.1, color=NETFLIX_RED)
if 'TV Show' in yearly_type.columns:
    ax.plot(yearly_type.index, yearly_type['TV Show'], color='#4fc3f7',
            linewidth=3, marker='s', markersize=6, label='Dizi', zorder=3)
    ax.fill_between(yearly_type.index, yearly_type['TV Show'], alpha=0.1, color='#4fc3f7')

ax.set_xlabel('Yıl', fontsize=13)
ax.set_ylabel('İçerik Sayısı', fontsize=13)
ax.set_title('Yıl Bazında Film vs Dizi Trendi', pad=15, fontsize=18)
ax.legend(fontsize=12, loc='upper left', facecolor=NETFLIX_CARD, edgecolor='#333')
ax.grid(axis='y', alpha=0.2)
ax.set_xticks(yearly_type.index)
ax.set_xticklabels([str(int(y)) for y in yearly_type.index], rotation=45)
plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/05_film_vs_dizi_trend.png', dpi=150, bbox_inches='tight')
plt.close()
print("  ✅ 05_film_vs_dizi_trend.png")

# ============================================
# 9. GRAFİK 6: Rating (Yaş Sınıfı) Dağılımı
# ============================================
ratings = df['rating'].value_counts().head(8)

fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.bar(
    ratings.index,
    ratings.values,
    color=COLORS[:8],
    edgecolor='none',
    width=0.6
)
for bar, val in zip(bars, ratings.values):
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 15,
            f'{val}', ha='center', va='bottom', fontsize=10, color=NETFLIX_TEXT)

ax.set_xlabel('Yaş Sınıfı', fontsize=13)
ax.set_ylabel('İçerik Sayısı', fontsize=13)
ax.set_title('İçerik Yaş Sınıfı (Rating) Dağılımı', pad=15, fontsize=18)
ax.grid(axis='y', alpha=0.2)
plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/06_rating_dagilimi.png', dpi=150, bbox_inches='tight')
plt.close()
print("  ✅ 06_rating_dagilimi.png")

# ============================================
# 10. GRAFİK 7: Aylık Ekleme Trendi (Heatmap)
# ============================================
monthly = df.groupby(['year_added', 'month_added']).size().unstack(fill_value=0)
monthly = monthly.loc[monthly.index.dropna()]
monthly.index = monthly.index.astype(int)
monthly.columns = ['Oca', 'Şub', 'Mar', 'Nis', 'May', 'Haz',
                    'Tem', 'Ağu', 'Eyl', 'Eki', 'Kas', 'Ara'][:len(monthly.columns)]

fig, ax = plt.subplots(figsize=(14, 8))
sns.heatmap(
    monthly,
    cmap='Reds',
    annot=True,
    fmt='d',
    linewidths=0.5,
    linecolor=NETFLIX_DARK,
    ax=ax,
    cbar_kws={'label': 'İçerik Sayısı'}
)
ax.set_title('Aylık İçerik Ekleme Haritası (Heatmap)', pad=15, fontsize=18)
ax.set_xlabel('Ay', fontsize=13)
ax.set_ylabel('Yıl', fontsize=13)
plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/07_aylik_heatmap.png', dpi=150, bbox_inches='tight')
plt.close()
print("  ✅ 07_aylik_heatmap.png")

# ============================================
# 11. GRAFİK 8: Film Süreleri Dağılımı
# ============================================
movie_durations = movies['duration'].dropna().str.replace(' min', '').astype(int)

fig, ax = plt.subplots(figsize=(12, 6))
ax.hist(movie_durations, bins=40, color=NETFLIX_RED, edgecolor=NETFLIX_DARK,
        alpha=0.85, linewidth=0.5)
ax.axvline(movie_durations.mean(), color='#ffa726', linestyle='--', linewidth=2,
           label=f'Ortalama: {movie_durations.mean():.0f} dk')
ax.axvline(movie_durations.median(), color='#4fc3f7', linestyle='--', linewidth=2,
           label=f'Medyan: {movie_durations.median():.0f} dk')
ax.set_xlabel('Süre (dakika)', fontsize=13)
ax.set_ylabel('Film Sayısı', fontsize=13)
ax.set_title('Film Sürelerinin Dağılımı', pad=15, fontsize=18)
ax.legend(fontsize=12, facecolor=NETFLIX_CARD, edgecolor='#333')
ax.grid(axis='y', alpha=0.2)
plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/08_film_sureleri.png', dpi=150, bbox_inches='tight')
plt.close()
print("  ✅ 08_film_sureleri.png")

# ============================================
# 12. GRAFİK 9: Dizi Sezon Dağılımı
# ============================================
show_seasons = shows['duration'].dropna().str.replace(' Seasons?', '', regex=True).astype(int)
season_counts = show_seasons.value_counts().sort_index().head(10)

fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.bar(
    season_counts.index.astype(str),
    season_counts.values,
    color='#4fc3f7',
    edgecolor=NETFLIX_DARK,
    width=0.6
)
for bar, val in zip(bars, season_counts.values):
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 5,
            f'{val}', ha='center', va='bottom', fontsize=10, color=NETFLIX_TEXT)

ax.set_xlabel('Sezon Sayısı', fontsize=13)
ax.set_ylabel('Dizi Sayısı', fontsize=13)
ax.set_title('Dizi Sezon Sayısı Dağılımı', pad=15, fontsize=18)
ax.grid(axis='y', alpha=0.2)
plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/09_dizi_sezonlar.png', dpi=150, bbox_inches='tight')
plt.close()
print("  ✅ 09_dizi_sezonlar.png")

# ============================================
# 13. ÖZET RAPOR
# ============================================
print("\n" + "=" * 60)
print("📌 ÖNEMLİ BULGULAR")
print("=" * 60)

print(f"""
🎬 1. EN ÇOK İÇERİK TÜRÜ:
   Film içerikleri %{movie_pct} ile çoğunluğu oluşturuyor.
   Toplam {movie_count:,} film ve {show_count:,} dizi mevcut.

📈 2. YILLIK BÜYÜME TRENDİ:
   Netflix'e en çok içerik {int(peak_year)} yılında eklenmiş ({int(peak_count):,} içerik).
   2015'ten itibaren büyük bir artış trendi gözlemleniyor.

🌍 3. EN ÇOK İÇERİK ÜRETEN ÜLKELER:
   {', '.join(top_countries.head(5).index.tolist())}

🎭 4. EN POPÜLER TÜRLER:
   {', '.join(top_genres.head(5).index.tolist())}

🎥 5. FİLM SÜRELERİ:
   Ortalama film süresi: {movie_durations.mean():.0f} dakika
   Medyan film süresi: {movie_durations.median():.0f} dakika

📺 6. DİZİ SEZONLARI:
   Ortalama sezon sayısı: {show_seasons.mean():.1f}
   Dizilerin %{(show_seasons == 1).sum() / len(show_seasons) * 100:.0f}'i tek sezonluk.

⭐ 7. RATING DAĞILIMI:
   En yaygın yaş sınıfı: {ratings.index[0]} ({ratings.values[0]:,} içerik)
""")

print(f"📁 Tüm grafikler '{OUTPUT_DIR}/' klasörüne kaydedildi.")
print("=" * 60)
print("✅ Analiz tamamlandı!")
