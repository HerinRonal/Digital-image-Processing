
from ultralytics import YOLO
import cv2

# Memanggil model YOLO
model = YOLO("yolov8n.pt")

# Membaca gambar
gambar = cv2.imread("DIP_Gebap/objek1.jpg")

if gambar is None:
    print("Gambar tidak ditemukan!")
    exit()

# Melakukan pengenalan objek
hasil = model(gambar)

# Menyimpan jumlah setiap objek
jumlah_objek = {}

# Memproses hasil deteksi
for result in hasil:
    for box in result.boxes:

        # Mengambil nama kelas objek
        kelas = int(box.cls[0])
        nama = model.names[kelas]

        # Menghitung jumlah objek
        if nama in jumlah_objek:
            jumlah_objek[nama] += 1
        else:
            jumlah_objek[nama] = 1

    # Membuat visualisasi hasil
    gambar_hasil = result.plot()

# Menampilkan hasil pengenalan
print("HASIL PENGENALAN OBJEK")
print("----------------------")

for nama, jumlah in jumlah_objek.items():
    print(nama, ":", jumlah)

print("----------------------")
print("Total objek:",
      sum(jumlah_objek.values()))

# Menyimpan gambar hasil
cv2.imwrite("DIP_Gebap/hasil_pengenalan.jpg", gambar_hasil)

# Menampilkan gambar
cv2.imshow("DIP_Gebap/Pengenalan Objek", gambar_hasil)

cv2.waitKey(0)
cv2.destroyAllWindows()
