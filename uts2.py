import cv2
import numpy as np
import matplotlib.pyplot as plt

# 1. Baca citra dan ubah ke grayscale
img = cv2.imread("gambar.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 2. Langkah 1: Mengurangi kecerahan sebesar 60 dengan saturasi (mencegah underflow)
gelap = cv2.subtract(gray, 60)

# 3. Langkah 2: Peregangan kontras linear (konversi ke float32 dulu agar akurat)
gelap_float = gelap.astype(np.float32)
r_min = np.min(gelap_float)
r_max = np.max(gelap_float)

if r_max - r_min > 0:
    peregangan = ((gelap_float - r_min) * 255.0 / (r_max - r_min)).astype(np.uint8)
else:
    peregangan = gelap.copy()

# 4. Langkah 3: Perataan Histogram (Histogram Equalization)
hist_eq = cv2.equalizeHist(gelap)

# 5. Hitung nilai rata-rata intensitas piksel (np.mean)
mean_gray = np.mean(gray)
mean_gelap = np.mean(gelap)
mean_peregangan = np.mean(peregangan)
mean_hist_eq = np.mean(hist_eq)

print("=== RATA-RATA INTENSITAS PIKSEL (SOAL 1) ===")
print(f"1. Asli Grayscale       : {mean_gray:.2f}")
print(f"2. Gelap (Saturasi -60) : {mean_gelap:.2f}")
print(f"3. Peregangan Kontras   : {mean_peregangan:.2f}")
print(f"4. Perataan Histogram   : {mean_hist_eq:.2f}")

# 6. Tampilkan perbandingan 4 gambar beserta nilai mean
gambar_list = [gray, gelap, peregangan, hist_eq]
judul_list = [
    f"Asli Grayscale\nMean: {mean_gray:.2f}",
    f"Gelap (-60)\nMean: {mean_gelap:.2f}",
    f"Peregangan Kontras\nMean: {mean_peregangan:.2f}",
    f"Perataan Histogram\nMean: {mean_hist_eq:.2f}"
]

plt.figure(figsize=(14, 4))
for i in range(4):
    plt.subplot(1, 4, i + 1)
    plt.imshow(gambar_list[i], cmap='gray', vmin=0, vmax=255)
    plt.title(judul_list[i])
    plt.axis('off')

plt.tight_layout()
plt.show()