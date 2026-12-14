import cv2

gambar = cv2.imread("gambar.jpg")

if gambar is None:
    print("Gambar tidak ditemukan!")
else:
    tambah = cv2.add(gambar, 50)
    kurang = cv2.subtract(gambar, 50)

    cv2.imshow("Citra Asli", gambar)
    cv2.imshow("Penjumlahan Skalar", tambah)
    cv2.imshow("Pengurangan Skalar", kurang)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
