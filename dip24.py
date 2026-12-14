import cv2

gambar = cv2.imread("gambar.jpg")

if gambar is None:
    print("Gambar tidak ditemukan!")
else:
    blur = cv2.GaussianBlur(gambar, (15, 15), 0)

    cv2.imshow("Citra Asli", gambar)
    cv2.imshow("Gaussian Blur", blur)
    cv2.waitKey(0)
    cv2.destroyAllWindows() 
