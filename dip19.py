import cv2
import numpy as np

# Membuat citra hitam berukuran 300 x 300
A = np.zeros((300, 300), dtype=np.uint8)
B = np.zeros((300, 300), dtype=np.uint8)

# Membuat area putih pada citra A
cv2.rectangle(
    A, (50, 50), (200, 200), 255, -1
)

# Membuat area putih pada citra B
cv2.rectangle(
    B, (150, 120), (250, 250), 255, -1
)

# Operasi Boolean
hasil_and = cv2.bitwise_and(A, B)
hasil_or = cv2.bitwise_or(A, B)
hasil_not = cv2.bitwise_not(A)
hasil_xor = cv2.bitwise_xor(A, B)

# Menampilkan hasil
cv2.imshow("Citra A", A)
cv2.imshow("Citra B", B)
cv2.imshow("AND", hasil_and)
cv2.imshow("OR", hasil_or)
cv2.imshow("NOT", hasil_not)
cv2.imshow("XOR", hasil_xor)

cv2.waitKey(0)
cv2.destroyAllWindows()
