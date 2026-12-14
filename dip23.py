import cv2

gambar = cv2.imread("gambar.jpg")

if gambar is None:
    print("Gambar tidak ditemukan!")
else:
    horizontal = cv2.flip(gambar, 1)
    vertikal = cv2.flip(gambar, 0)
    keduanya = cv2.flip(gambar, -1)

    cv2.imshow("Citra Asli", gambar)
    cv2.imshow("Flipping Horizontal", horizontal)
    cv2.imshow("Flipping Vertikal", vertikal)
    cv2.imshow("Flipping Keduanya", keduanya)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
