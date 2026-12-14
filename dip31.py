import cv2
import numpy as np
import matplotlib.pyplot as plt

# 1. Baca gambar asli 'adeline.jpg' dalam mode Grayscale
img_original = cv2.imread('gambar.jpg', cv2.IMREAD_GRAYSCALE)

if img_original is None:
    raise FileNotFoundError("Gambar 'gambar.jpg' tidak ditemukan. Pastikan nama file sudah benar.")

# ============================================================
# HASIL 1: Membuktikan Citra Cenderung Gelap (Piksel Menumpuk di Kiri)
# ============================================================
# Kurangi kecerahan secara drastis agar piksel bergeser ke kiri
img_dark = np.clip(img_original.astype(np.int16) - 100, 0, 255).astype(np.uint8)

hist_dark = cv2.calcHist([img_dark], [0], None, [256], [0, 256])
max_y_dark = np.max(hist_dark[1:-1]) * 1.1

plt.figure(figsize=(10, 5))
plt.suptitle("HASIL 1: PEMBUKTIAN CITRA GELAP", fontsize=14, fontweight='bold')

plt.subplot(1, 2, 1)
plt.imshow(img_dark, cmap='gray', vmin=0, vmax=255)
plt.title("Citra Dimanipulasi Menjadi Gelap")
plt.axis('off')

plt.subplot(1, 2, 2)
plt.plot(hist_dark, color='black', linewidth=1.5)
plt.xlim([0, 256])
plt.ylim([0, max_y_dark])
plt.grid(True, linestyle='--', alpha=0.5)
plt.title("Histogram Gelap")
plt.xlabel("Banyak piksel di sebelah kiri\nCitra cenderung gelap.", fontsize=11, color='darkred', fontweight='bold')

plt.tight_layout()
plt.show()  # Jendela 1 akan muncul, tutup jendela ini untuk memunculkan Hasil 2
# ============================================================
# HASIL 2: Membuktikan Citra Cenderung Terang (Piksel Menumpuk di Kanan)
# ============================================================
# Tambah kecerahan secara drastis agar piksel bergeser ke kanan
img_bright = np.clip(img_original.astype(np.int16) + 100, 0, 255).astype(np.uint8)

hist_bright = cv2.calcHist([img_bright], [0], None, [256], [0, 256])
max_y_bright = np.max(hist_bright[1:-1]) * 1.1

plt.figure(figsize=(10, 5))
plt.suptitle("HASIL 2: PEMBUKTIAN CITRA TERANG", fontsize=14, fontweight='bold')

plt.subplot(1, 2, 1)
plt.imshow(img_bright, cmap='gray', vmin=0, vmax=255)
plt.title("Citra Dimanipulasi Menjadi Terang")
plt.axis('off')

plt.subplot(1, 2, 2)
plt.plot(hist_bright, color='orange', linewidth=1.5)
plt.xlim([0, 256])
plt.ylim([0, max_y_bright])
plt.grid(True, linestyle='--', alpha=0.5)
plt.title("Histogram Terang")
plt.xlabel("Banyak piksel di sebelah kanan =\nCitra cenderung terang.", fontsize=11, color='darkorange', fontweight='bold')

plt.tight_layout()
plt.show()  # Jendela 2 akan muncul, tutup jendela ini untuk memunculkan Hasil 3
# ============================================================
# HASIL 3: Membuktikan Kontras Rendah (Piksel Terkumpul di Rentang Sempit)
# ============================================================
# Kompres rentang piksel agar berhimpitan di tengah (kontras dipersempit)
img_low_contrast = (img_original * 0.2 + 100).astype(np.uint8)
hist_low_contrast = cv2.calcHist([img_low_contrast], [0], None, [256], [0, 256])
max_y_low = np.max(hist_low_contrast[1:-1]) * 1.1

plt.figure(figsize=(10, 5))
plt.suptitle("HASIL 3: PEMBUKTIAN KONTRAS RENDAH", fontsize=14, fontweight='bold')

plt.subplot(1, 2, 1)
plt.imshow(img_low_contrast, cmap='gray', vmin=0, vmax=255)
plt.title("Citra Dimanipulasi Menjadi Kontras Rendah")
plt.axis('off')

plt.subplot(1, 2, 2)
plt.plot(hist_low_contrast, color='blue', linewidth=1.5)
plt.xlim([0, 256])
plt.ylim([0, max_y_low])
plt.grid(True, linestyle='--', alpha=0.5)
plt.title("Histogram Kontras Rendah (Sempit)")
plt.xlabel("Piksel terkumpul pada rentang sempit =\nCitra mungkin memiliki kontras rendah.", fontsize=11, color='darkblue', fontweight='bold')
plt.tight_layout()
plt.show()  # Jendela 3 akan muncul, tutup jendela ini untuk memunculkan Hasil 4

# ============================================================
# HASIL 4: Membuktikan Kontras Luas (Piksel Tersebar di Rentang Luas)
# ============================================================
# Gunakan Histogram Equalization agar rentang piksel melebar maksimal dari 0-255
img_high_contrast = cv2.equalizeHist(img_original)
hist_high_contrast = cv2.calcHist([img_high_contrast], [0], None, [256], [0, 256])
max_y_high = np.max(hist_high_contrast[1:-1]) * 1.1

plt.figure(figsize=(10, 5))
plt.suptitle("HASIL 4: PEMBUKTIAN KONTRAS LUAS", fontsize=14, fontweight='bold')

plt.subplot(1, 2, 1)
plt.imshow(img_high_contrast, cmap='gray', vmin=0, vmax=255)
plt.title("Citra Dimanipulasi Menjadi Kontras Luas")
plt.axis('off')

plt.subplot(1, 2, 2)
plt.plot(hist_high_contrast, color='green', linewidth=1.5)
plt.xlim([0, 256])
plt.ylim([0, max_y_high])
plt.grid(True, linestyle='--', alpha=0.5)
plt.title("Histogram Kontras Luas (Lebar)")
plt.xlabel("Piksel tersebar pada rentang yang luas =\nCitra memiliki rentang kontras yang lebih luas.", fontsize=11, color='darkgreen', fontweight='bold')
plt.tight_layout()
plt.show()  # Selesai