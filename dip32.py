import cv2
import matplotlib.pyplot as plt
import numpy as np

# 1. Membaca citra digital
img = cv2.imread('gambar.jpg')

# 2. Mengubah citra berwarna menjadi grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 3. Menghitung histogram
histogram = cv2.calcHist([gray], [0], None, [256], [0, 256])

# 4. Menghitung jumlah seluruh piksel
jumlah_piksel = gray.size

print("Jumlah seluruh piksel:", jumlah_piksel)

# 5. Menampilkan citra grayscale dan histogram
plt.figure(figsize=(10, 5))

# Menampilkan citra grayscale
plt.subplot(1, 2, 1)
plt.imshow(gray, cmap='gray')
plt.title('Citra Grayscale')
plt.axis('off')

# Menampilkan grafik histogram
plt.subplot(1, 2, 2)
plt.plot(histogram, color='black')
plt.title('Histogram Citra')
plt.xlabel('Intensitas Piksel')
plt.ylabel('Jumlah Piksel')
plt.xlim([0, 256])

plt.tight_layout()
plt.show()