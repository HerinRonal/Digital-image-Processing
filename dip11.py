import cv2

gambar = cv2.imread("gambar.jpg")

if gambar is None:
    print("Gambar tidak ditemukan!")
else:
    hasil = cv2.blur(gambar, (3, 3))

    cv2.imshow("Citra Asli", gambar)
    cv2.imshow("Citra Hasil", hasil)

    cv2.waitKey(0)
    cv2.destroyAllWindows()