from deleted import hapus_mahasiswa
from read import lihat_mahasiswa
from insert import tambah_mahasiswa
from update import update_mahasiswa

while True:
    print("==============================")
    print(" STUDENT MANAGEMENT SYSTEM")
    print("==============================")
    print("1. Tambah Mahasiswa")
    print("2. Lihat Data Mahasiswa")
    print("3. Update Data Mahasiswa")
    print("4. Hapus Data Mahasiswa")
    print("5. Keluar")


    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        nim = input("Masukkan NIM: ")
        nama = input("Masukkan nama: ")
        jurusan = input("Masukkan jurusan: ")
        umur = int(input("Masukkan umur: "))
        tambah_mahasiswa(nim,nama,jurusan,umur)

    elif pilihan == "2":
        lihat_mahasiswa()

    elif pilihan == "3":
        nim_lama = input("Masukkan NIM lama: ")
        nim_baru = input("Masukkan NIM baru: ")
        nama = input("Masukkan nama baru: ")
        jurusan = input("Masukkan jurusan baru: ")
        umur = int(input("Masukkan umur baru: "))

        update_mahasiswa(nim_lama, nim_baru, nama, jurusan, umur)

    elif pilihan == "4":
        nim = input("Masukkan NIM: ")
        hapus_mahasiswa(nim)

    elif pilihan == "5":
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid.")