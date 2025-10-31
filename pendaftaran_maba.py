data_mahasiswa = {}

def tambah_mahasiswa():
    nim = input("Masukkan NIM: ")
    if nim in data_mahasiswa:
        print("NIM sudah terdaftar.")
        return
    nama = input("Masukkan Nama: ")
    prodi = input("Masukkan Prodi: ")
    try:
        ipk = float(input("Masukkan IPK: "))
    except ValueError:
        print("IPK harus berupa angka!")
        return
    data_mahasiswa[nim] = {"Nama": nama, "Prodi": prodi, "IPK": ipk}
    print("Mahasiswa berhasil ditambahkan!")

def tampilkan_semua():
    if not data_mahasiswa:
        print("Belum ada data mahasiswa.")
    else:
        print("\nDaftar Mahasiswa:")
        for nim, info in data_mahasiswa.items():
            print(f"NIM: {nim}, Nama: {info['Nama']}, Prodi: {info['Prodi']}, IPK: {info['IPK']}")
    print()

def cari_mahasiswa():
    nim = input("Masukkan NIM yang ingin dicari: ")
    if nim in data_mahasiswa:
        info = data_mahasiswa[nim]
        print(f"NIM: {nim}, Nama: {info['Nama']}, Prodi: {info['Prodi']}, IPK: {info['IPK']}")
    else:
        print("Mahasiswa tidak ditemukan.")

def hapus_mahasiswa():
    nim = input("Masukkan NIM yang ingin dihapus: ")
    if nim in data_mahasiswa:
        del data_mahasiswa[nim]
        print("Data mahasiswa berhasil dihapus.")
    else:
        print("NIM tidak ditemukan.")

while True:
    print("\n=== MENU APLIKASI PENDAFTARAN MAHASISWA BARU ===")
    print("1. Tambah Mahasiswa")
    print("2. Tampilkan Semua Mahasiswa")
    print("3. Cari Mahasiswa Berdasarkan NIM")
    print("4. Hapus Mahasiswa Berdasarkan NIM")
    print("5. Keluar")

    pilihan = input("Pilih menu (1-5): ")
    if pilihan == "1":
        tambah_mahasiswa()
    elif pilihan == "2":
        tampilkan_semua()
    elif pilihan == "3":
        cari_mahasiswa()
    elif pilihan == "4":
        hapus_mahasiswa()
    elif pilihan == "5":
        print("Keluar dari program.")
        break
    else:
        print("Pilihan kamu tidak valid!")