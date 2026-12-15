
import cv2
import matplotlib.pyplot as plt
from tkinter import Tk, filedialog

# Memilih gambar
root = Tk()
root.withdraw()

path = filedialog.askopenfilename(
    title="Pilih Gambar",
    filetypes=[("Image", "*.jpg *.jpeg *.png *.bmp")]
)

if not path:
    print("Gambar tidak dipilih!")
    exit()

# Membaca gambar
image = cv2.imread(path)

# Mengubah ke grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Global Thresholding
threshold_value = 127

_, result = cv2.threshold(
    gray,
    threshold_value,
    255,
    cv2.THRESH_BINARY
)

# Menampilkan hasil
plt.figure(figsize=(10, 5))

plt.subplot(1, 2, 1)
plt.imshow(gray, cmap="gray")
plt.title("Grayscale")
plt.axis("off")

plt.subplot(1, 2, 2)
plt.imshow(result, cmap="gray")
plt.title("Global Thresholding")
plt.axis("off")

plt.tight_layout()
plt.show()

# Menyimpan hasil
cv2.imwrite("hasil_global_thresholding.png", result)

print("Global Thresholding berhasil!")
print("Nilai Threshold:", threshold_value)
