import cv2
import matplotlib.pyplot as plt

# Membaca citra berwarna
gambar = cv2.imread("gambar.jpg")

if gambar is None:
    print("Gambar tidak ditemukan!")
else:
    # Mengubah citra BGR menjadi grayscale
    grayscale = cv2.cvtColor(
        gambar, cv2.COLOR_BGR2GRAY
    )

    # Menghitung histogram
    histogram = cv2.calcHist(
        [grayscale],
        [0],
        None,
        [256],
        [0, 256]
    )

    # Menampilkan citra dan histogram
    plt.figure(figsize=(10, 5))

    plt.subplot(1, 2, 1)
    plt.imshow(grayscale, cmap="gray")
    plt.title("Citra Grayscale")
    plt.axis("off")

    plt.subplot(1, 2, 2)
    plt.plot(histogram)
    plt.title("Histogram Citra")
    plt.xlabel("Intensitas Piksel")
    plt.ylabel("Jumlah Piksel")
    plt.xlim([0, 255])

    plt.tight_layout()
    plt.show()