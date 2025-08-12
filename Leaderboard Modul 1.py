import seaborn as sns  # Library untuk visualisasi data
import matplotlib.pyplot as plt  # Library untuk membuat grafik
import warnings  # Library untuk pengaturan peringatan
warnings.filterwarnings('ignore')
import pandas as pd


df = pd.DataFrame({
    'Nama': [
'Adinda Prilly Cindana',
'Rifio Riztriano',
'Dian Margaretha Nainggolan',
'Zahrah Mahfuzah',
'Rizky Jemal Safryan',
'Abdul Azis'
    ],
    'score leaderboard': [
        12,  # Adinda Prilly Cindana
        7,   # Rifio Riztriano
        11,   # Dian Margaretha Nainggolan
        13,  # Zahrah Mahfuzah
        13,   # Rizky Jemal Safryan
        7 # Abdul Azis
    ]
})

# Mengurutkan berdasarkan kolom 'score leaderboard Modul 1' secara descending (dari nilai tertinggi ke terendah)
# dan mereset indeks setelah pengurutan. Mengambil 10 baris teratas setelah pengurutan.
df_sorted = df.sort_values(by=['score leaderboard'], ascending=False).reset_index(drop=True)
print(df_sorted)
