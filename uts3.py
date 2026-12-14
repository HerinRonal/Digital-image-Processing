import cv2
import numpy as np
import matplotlib.pyplot as plt

# Variabel wajib berdasarkan 2 digit terakhir NIM = 12
N = 12

# 1. Persiapan Kanvas & Citra (Grayscale, ukuran 200 x 200 piksel)
img = cv2.imread("gambar.jpg", cv2.IMREAD_GRAYSCALE)
citra_A = cv2.resize(img, (200, 200))

# 2. Operasi Geometri (Translasi: kanan +N, atas -15)
tx = N    # +12 piksel ke kanan
ty = -15  # -15 piksel ke atas
M = np.float32([[1, 0, tx],
                [0, 1, ty]])

citra_B = cv2.warpAffine(citra_A, M, (200, 200))

# 3. Operasi Aritmetika (Pengurangan Berurutan dengan Saturasi)
selisih_1 = cv2.subtract(citra_A, citra_B)
selisih_2 = cv2.subtract(citra_B, citra_A)

# 4. Operasi Boolean (Penggabungan dengan Bitwise OR)
hasil_or = cv2.bitwise_or(selisih_1, selisih_2)

# 5. Cetak nilai rata-rata intensitas ke terminal
mean_s1 = np.mean(selisih_1)
mean_s2 = np.mean(selisih_2)

print("=== RATA-RATA INTENSITAS SELISIH (SOAL 2) ===")
print(f"Mean selisih_1 (A - B) : {mean_s1:.4f}")
print(f"Mean selisih_2 (B - A) : {mean_s2:.4f}")

# Tampilkan keempat gambar dalam satu layar
fig, axes = plt.subplots(1, 4, figsize=(15, 4))
titles = [
    "citra_A (Asli 200x200)",
    f"selisih_1 (A - B)\nMean: {mean_s1:.2f}",
    f"selisih_2 (B - A)\nMean: {mean_s2:.2f}",
    "hasil_or (Bitwise OR)"
]
images = [citra_A, selisih_1, selisih_2, hasil_or]

for ax, title, image in zip(axes, titles, images):
    ax.imshow(image, cmap='gray', vmin=0, vmax=255)
    ax.set_title(title)
    ax.axis('off')

plt.tight_layout()
plt.show()