# SOAL 4 - KERNEL KIRSCH ARAH SELATAN (S)

import cv2
from librosa import cite
import numpy as np

# Membaca citra
gambar = cv2.imread("gambar.jpg")

# Mengubah citra menjadi grayscale
gray = cv2.cvtColor(gambar, cv2.COLOR_BGR2GRAY)

# Definisi 8 Kernel Kirsch dari Utara (N) sampai Barat Laut (NW)
N = np.array([
    [ 5,  5,  5],
    [-3,  0, -3],
    [-3, -3, -3]
])

NE = np.array([
    [-3,  5,  5],
    [-3,  0,  5],
    [-3, -3, -3]
])

E = np.array([
    [-3, -3,  5],
    [-3,  0,  5],
    [-3, -3,  5]
])

SE = np.array([
    [-3, -3, -3],
    [-3,  0,  5],
    [-3,  5,  5]
])

S = np.array([
    [-3, -3, -3],
    [-3,  0, -3],
    [ 5,  5,  5]
])

SW = np.array([
    [-3, -3, -3],
    [ 5,  0, -3],
    [ 5,  5, -3]
])

W = np.array([
    [ 5, -3, -3],
    [ 5,  0, -3],
    [ 5, -3, -3]
])

NW = np.array([
    [ 5,  5, -3],
    [ 5,  0, -3],
    [-3, -3, -3]
])

# Menggabungkan seluruh kernel
kernels = {
    "Utara (N)": N,
    "Timur Laut (NE)": NE,
    "Timur (E)": E,
    "Tenggara (SE)": SE,
    "Selatan (S)": S,
    "Barat Daya (SW)": SW,
    "Barat (W)": W,
    "Barat Laut (NW)": NW
}

print("=== SOAL 4 - KERNEL KIRSCH (PATOKAN SELATAN / S) ===")
daftar_respons = []

for arah, k in kernels.items():
    # Melakukan konvolusi pada setiap arah
    hasil = cv2.filter2D(gray, cv2.CV_32F, k)
    
    # Mengambil nilai absolut dari setiap respons
    absolut = np.abs(hasil)
    
    # Menghitung nilai respons maksimum pada arah tersebut
    maks_arah = np.max(absolut)
    
    print(f"\nArah {arah}:")
    print(k)
    print(f"Nilai respons maksimum (absolut): {maks_arah}")
    
    daftar_respons.append(absolut)

# Menggabungkan seluruh respons (nilai maksimum dari delapan arah)
hasil_akhir = np.maximum.reduce(daftar_respons)

# Nilai respons maksimum keseluruhan berdasarkan nilai absolut
maks_total = np.max(hasil_akhir)
print("\n" + "-" * 45)
print(f"NILAI RESPONS MAKSIMUM KESELURUHAN : {maks_total}")
print("-" * 45)

# Mengubah hasil ke format uint8
hasil_akhir = cv2.convertScaleAbs(hasil_akhir)

# Menampilkan hasil
cv2.imshow("Citra Asli", gambar)
cv2.imshow("Grayscale", gray)
cv2.imshow("Kirsch Edge Detection - Soal 4", hasil_akhir)

cv2.waitKey(0)
cv2.destroyAllWindows()[cite: 3]