import cv2

citra1 = cv2.imread("gambar.jpg")
citra2 = cv2.imread("gambar.jpg")

if citra1 is None or citra2 is None:
    print("Gambar tidak ditemukan!")
elif citra1.shape != citra2.shape:
    print("Ukuran kedua gambar harus sama!")
else:
    hasil = cv2.subtract(citra1, citra2)

    cv2.imshow("Citra A", citra1)
    cv2.imshow("Citra B", citra2)
    cv2.imshow("Hasil Pengurangan", hasil)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
