def hitung_statistik(angka_list):
    total = sum(angka_list)
    rata = total / len(angka_list)
    maks = max(angka_list)
    minm = min(angka_list)
    genap = len([x for x in angka_list if x % 2 == 0])
    ganjil = len(angka_list) - genap

    print(f"Rata-rata: {rata}")
    print(f"Maksimum: {maks}")
    print(f"Minimum: {minm}")
    print(f"Jumlah angka: {len(angka_list)}")
    print(f"Angka genap: {genap}")
    print(f"Angka ganjil: {ganjil}")

try:
    data = input("Masukkan daftar angka (pisahkan dengan koma): ")
    angka_list = [float(x.strip()) for x in data.split(",")]
    hitung_statistik(angka_list)
except ValueError:
    print("Anda hanya boleh memasukkan angka!")