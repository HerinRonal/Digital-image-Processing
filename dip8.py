
# Menggambar primitif bitmap

import cv2
import numpy as np

# Membuat kanvas putih berukuran 600 x 400
gambar = np.ones(
    (400, 600, 3),
    dtype=np.uint8
) * 255

# 1. Membuat titik merah
gambar[50, 50] = (0, 0, 255)

# Agar titik terlihat jelas, buat lingkaran kecil
cv2.circle(
    gambar,
    (50, 50),
    6,
    (0, 0, 255),
    -1
)

# 2. Menggambar garis biru
cv2.line(
    gambar,
    (100, 50),
    (300, 100),
    (255, 0, 0),
    3
)

# 3. Menggambar persegi panjang hijau
cv2.rectangle(
    gambar,
    (50, 130),
    (220, 250),
    (0, 180, 0),
    3
)

# 4. Menggambar lingkaran merah
cv2.circle(
    gambar,
    (350, 190),
    60,
    (0, 0, 255),
    3
)

# 5. Menggambar poligon ungu
titik = np.array([
    [450, 130],
    [550, 130],
    [580, 220],
    [500, 270],
    [430, 220]
], dtype=np.int32)
cv2.polylines(
    gambar,
    [titik],
    True,
    (180, 0, 180),
    3
)

# 6. Menambahkan teks
cv2.putText(
    gambar,
    "Primitif Bitmap",
    (180, 350),
    cv2.FONT_HERSHEY_SIMPLEX,
    1,
    (0, 0, 0),
    2
)

# Menampilkan hasil
cv2.imshow("Primitif Citra Bitmap", gambar)

# Menyimpan hasil dalam format BMP
berhasil = cv2.imwrite(
    "primitif_bitmap.bmp",
    gambar
)

print("Penyimpanan berhasil:", berhasil)
print("Dimensi citra:", gambar.shape)

cv2.waitKey(0)
cv2.destroyAllWindows()