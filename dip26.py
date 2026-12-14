import cv2
import numpy as np
import matplotlib.pyplot as plt

# Membaca citra
gambar = cv2.imread("gambar.jpg")

if gambar is None:
    print("Gambar tidak ditemukan!")
else:
    # Mengubah citra menjadi grayscale
    abu = cv2.cvtColor(gambar, cv2.COLOR_BGR2GRAY)

    # Menghitung Sobel X dan Sobel Y
    sobel_x = cv2.Sobel(abu, cv2.CV_64F, 1, 0, ksize=3)
    sobel_y = cv2.Sobel(abu, cv2.CV_64F, 0, 1, ksize=3)

    # Menghitung Gradient Magnitude
    magnitude = np.sqrt(sobel_x**2 + sobel_y**2)

    # Menampilkan empat gambar dengan sumbu koordinat
    plt.figure(figsize=(10, 7))

    plt.subplot(2, 2, 1)
    plt.imshow(abu, cmap="gray")
    plt.title("Original")
    plt.xlabel("X")
    plt.ylabel("Y")

    plt.subplot(2, 2, 2)
    plt.imshow(sobel_x, cmap="gray")
    plt.title("Sobel X")
    plt.xlabel("X")
    plt.ylabel("Y")

    plt.subplot(2, 2, 3)
    plt.imshow(sobel_y, cmap="gray")
    plt.title("Sobel Y")
    plt.xlabel("X")
    plt.ylabel("Y")

    plt.subplot(2, 2, 4)
    plt.imshow(magnitude, cmap="gray")
    plt.title("Gradient Magnitude")
    plt.xlabel("X")
    plt.ylabel("Y")

    plt.tight_layout()
    plt.show()