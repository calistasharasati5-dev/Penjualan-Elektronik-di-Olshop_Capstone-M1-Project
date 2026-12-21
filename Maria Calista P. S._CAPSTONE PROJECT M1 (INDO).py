# Selamat datang di E-Olshop

# Menu utama :
# 1. Menu Baca -> Menampilkan data
# 2. Menu Ciptakan -> Menambahkan data
# 3. Menu Perbarui -> Mengubah data
# 4. Menu Hapus -> Menghapus data
# 5. Menu beli -> Membeli produk elektronik 
# 6. Menu program keluar

# Masukkan angka menu yang ingin dijalankan : 1

# Pilihan tampilan data :

# 1. Menampilkan semua data 
# (jika ada data maka tampilkan, jika tidak ada maka menampilkan pemberitahuan data tidak ada kembali ke menu baca)

# Output menampilkan semua data
# Daftar Barang Elektronik
# Jenis barang      | Merek         | Nama elektronik       | Kondisi produk        | Harga         | Stok  | Lokasi
# Smartphone        | ELLPA         | ELLPA Zphone          | Baru                  | 1500000       | 5     | Jakarta
# Smart TV          | Sumsang       | TV Sumsang ULED       | Baru                  | 7899000       | 10    | Jakarta
# Laptop            | Occlus        | Digibook Occlus       | Bekas                 | 26600000      | 25    | Jakarta

# 2. Menampilkan data berdasarkan kode/primary key 
# (jika tidak ada data maka menampilkan pemberitahuan: data tidak ada, lalu kembali ke menu baca,
# jika ada data maka tampilkan dan masukkan input primary key, 
# jika tidak ada data maka menampilkan pemberitahuan : data tidak ada, lalu kembali ke menu baca, 
# jika ada data yang diinput primary key-nya maka menampilkan data sesuai dengan memasukkan pengguna)

# Output menampilkan data berdasarkan primary key
# Daftar Barang Elektronik
# Kode      | Jenis barang      | Merek         | Nama elektronik       | Kondisi produk        | Harga         | Stok  | Lokasi
# 001       | Smartphone        | ELLPA         | ELLPA Zphone          | Baru                  | 1500000       | 5     | Jakarta
# 002       | Smart TV          | Sumsang       | TV Sumsang ULED       | Baru                  | 7899000       | 10    | Jakarta
# 003       | Laptop            | Occlus        | Digibook Occlus       | Bekas                 | 26600000      | 25    | Jakarta

# 3. Kembali ke menu utama


# Masukkan angka menu yang ingin dijalankan : 2

# Pilihan tampilan data :

# 1. Masukkan user input dengan kode/primary key
# Jika menemukan data yang duplikat maka tampilkan "Data sudah ada",lalu kembali ke menu cipatakan,
# Jika tidak menemukan data yang duplikat maka masukkan input data oleh user dan tampilkan penyimpanan data,
# lalu ada pilihan simpan data : Ya/Tidak , jika "Ya" maka menampilkan pemberitahuan : Data berhasil disimpan, jika "Tidak",lalu kembali ke menu ciptakan,

# Data untuk menambah data
# Masukkan kode/primary key  : 004
# Masukkan jenis barang      : Kamera
# Masukkan Merek             : Ynos
# Masukkan Nama elektronik   : CAM360 4K
# Masukkan Kondisi produk    : Bekas
# Masukkan Harga             : 350000
# Masukkan Stok              : 6
# Masukkan Lokasi            : Jakarta

# Output
# Daftar Barang Elektronik
# Kode      | Jenis barang      | Merek         | Nama elektronik       | Kondisi produk        | Harga         | Stok  | Lokasi
# 001       | Smartphone        | ELLPA         | ELLPA Zphone          | Baru                  | 1500000       | 5     | Jakarta
# 002       | Smart TV          | Sumsang       | TV Sumsang ULED       | Baru                  | 7899000       | 10    | Jakarta
# 003       | Laptop            | Occlus        | Digibook Occlus       | Bekas                 | 26600000      | 25    | Jakarta
# 004       | Kamera            | Ynos          | CAM360 4K             | Bekas                 | 350000        | 6     | Jakarta

# 2. Kembali ke menu utama


# Masukkan angka menu yang ingin dijalankan : 3

# Pilihan mengubah data :

# 1. Masukkan user input dengan kode/primary key
# Jika tidak menemukan data, maka tampilkan pemberitahuan : Data yang anda cari tidak ada, lalu kembali ke menu perbarui
# Jika menemukan data yang sudah ada, maka tampilkan data berdasarkan kode/primary key, lanjutkan pembaruan : Ya/Tidak
# Masukkan Jenis barang     :
# Masukkan merek            :
# Masukkan Nama elektronik  :
# Masukkan Kondisi produk   :
# Masukkan Harga            :
# Masukkan stok             :
# Masukkan Lokasi           :
# Masukkan kode             :
# Perbarui data : Ya/Tidak , jika ya tampilkan pemberitahuan : Data berhasil diperbarui, jika tidak kembali ke menu perbarui

# 2. Kembali ke menu utama

# Contoh data baru yang ingin diubah
# Masukkan Jenis barang     : Headphone
# Masukkan merek            : LBJ
# Masukkan Nama elektronik  : LBJ Tune 600NC
# Masukkan Kondisi produk   : Baru
# Masukkan Harga            : 932000
# Masukkan stok             : 2
# Masukkan Lokasi           : Jakarta
# Masukkan kode             : 002


# Masukkan angka menu yang ingin dijalankan : 4

# Pilihan menghapus data :

# 1. Masukkan user input dengan kode/primary key
# Jika tidak menemukan data, maka tampilkan pemberitahuan : Data yang anda cari tidak ada, lalu kembali ke menu hapus
# Jika menemukan data yang sudah ada, maka tampilkan menu opsi penghapusan data
# Masukkan kode data yang ingin dihapus :
# Hapus data : Ya/Tidak , jika ya tampilkan pemberitahuan : Data telah berhasil dihapus, jika tidak kembali ke menu hapus

# 2. Kembali ke menu utama


# Masukkan angka menu yang ingin dijalankan : 5

# Saat proses membeli, gunakanlah system menampilkan keranjang belanja atau cart
# Sebelum memberi uang, masukkan kata sandi dahulu, jika kata sandi tidak memenuhi, maka meminta isi ulang kata sandi yang benar
# Kata sandi : sedihduitberkurang
# Kalau uangnya lebih kecil dari total harga belanjanya akan diminta input ulang sampai uangnya cukup.
# Saat selesai membeli barang electronik jangan lupa untuk mengurangi stock dari barang elektronik yang dibeli, dan kemudian kosongkan cartnya


# Hasil sistem pemograman

# Data Barang Elektronik
data_barang = [
    {
        "kode": "001",
        "jenis": "Smartphone",
        "merek": "ELLPA",
        "nama": "ELLPA Zphone",
        "kondisi": "Baru",
        "harga": 1500000,
        "stok": 5,
        "lokasi": "Jakarta"
    },
    {
        "kode": "002",
        "jenis": "Smart TV",
        "merek": "Sumsang",
        "nama": "TV Sumsang ULED",
        "kondisi": "Baru",
        "harga": 7899000,
        "stok": 10,
        "lokasi": "Jakarta"
    },
    {
        "kode": "003",
        "jenis": "Laptop",
        "merek": "Occlus",
        "nama": "Digibook Occlus",
        "kondisi": "Bekas",
        "harga": 26600000,
        "stok": 25,
        "lokasi": "Jakarta"
    }
]


# Function untuk menampilkan tabel (1)
def tampilkan_tabel(data):

    print("-" * 120)
    print(f'{"Kode":<8} | {"Jenis barang":<15} | {"Merek":<12} | {"Nama elektronik":<20} | {"Kondisi":<10} | {"Harga":<12} | {"Stok":<5} | {"Lokasi":<10}')
    print("-" * 120)

    for barang in data:
        print(f'{barang["kode"]:<8} | {barang["jenis"]:<15} | {barang["merek"]:<12} | {barang["nama"]:<20} | {barang["kondisi"]:<10} | {barang["harga"]:<12} | {barang["stok"]:<5} | {barang["lokasi"]:<10}')

    print("-" * 120)


# Function Menu Baca
def menu_baca():

    while True:
        print("\nPilihan tampilan data:")
        print("1. Menampilkan semua data")
        print("2. Menampilkan data berdasarkan kode/primary key")
        print("3. Kembali ke menu utama")

        pilihan = input("\nMasukkan pilihan tampilan data: ")

        # Pilihan 1: Menampilkan semua data
        if pilihan == "1":

            if len(data_barang) > 0:
                print("\nDaftar Barang Elektronik")
                tampilkan_tabel(data_barang)

            else:
                print("\nData tidak ada!")

        # Pilihan 2: Menampilkan berdasarkan Primary Key
        elif pilihan == "2":

            if len(data_barang) > 0:

                kode = input("\nMasukkan kode/primary key: ")

                hasil = []

                for barang in data_barang:
                    if barang["kode"] == kode:
                        hasil.append(barang)

                if len(hasil) > 0:
                    print("\nData Barang Elektronik")
                    tampilkan_tabel(hasil)

                else:
                    print("\nData tidak ada!")

            else:
                print("\nData tidak ada!")

        # Pilihan 3: Kembali ke menu utama
        elif pilihan == "3":
            print("\nKembali ke menu utama...")
            break




# Function Menu Ciptakan (2)
def menu_ciptakan():

    while True:

        print("\nPilihan Ciptakan Data:")
        print("1. Menambahkan data barang elektronik")
        print("2. Kembali ke menu utama")

        pilihan = input("\nMasukkan pilihan ciptakan: ")

        # Pilihan 1: Menambahkan data
        if pilihan == "1":

            kode = input("\nMasukkan kode/primary key: ")

            # Mengecek primary key
            data_sama = False

            for barang in data_barang:
                if barang["kode"] == kode:
                    data_sama = True

            if data_sama:
                print("\nData sudah ada!")

            else:

                print("\nData untuk menambah barang")

                jenis = input("Masukkan jenis barang       : ")
                merek = input("Masukkan Merek              : ")
                nama = input("Masukkan Nama elektronik    : ")
                kondisi = input("Masukkan Kondisi produk     : ")
                harga = int(input("Masukkan Harga              : "))
                stok = int(input("Masukkan Stok               : "))
                lokasi = input("Masukkan Lokasi             : ")

                # Menampung data baru
                data_baru = {
                    "kode": kode,
                    "jenis": jenis,
                    "merek": merek,
                    "nama": nama,
                    "kondisi": kondisi,
                    "harga": harga,
                    "stok": stok,
                    "lokasi": lokasi
                }

                print("\nData yang akan disimpan:")
                tampilkan_tabel([data_baru])

                simpan = input("\nApakah ingin menyimpan data? (Ya/Tidak): ")

                if simpan.lower() == "ya":

                    data_barang.append(data_baru)

                    print("\nData berhasil disimpan!")

                    print("\nDaftar Barang Elektronik")
                    tampilkan_tabel(data_barang)

                elif simpan.lower() == "tidak":

                    print("\nData tidak disimpan!")

                else:
                    print("\nPilihan tidak tersedia!")

        # Pilihan 2: Kembali ke menu utama
        elif pilihan == "2":
            print("\nKembali ke menu utama...")
            break




# Function Menu Perbarui (3)
def menu_perbarui():

    while True:

        print("\nPilihan mengubah data:")
        print("1. Mengubah data barang elektronik")
        print("2. Kembali ke menu utama")

        pilihan = input("\nMasukkan pilihan mengubah data: ")

        # Pilihan 1: Mengubah data
        if pilihan == "1":

            kode = input("\nMasukkan kode/primary key: ")

            # Mencari data berdasarkan primary key
            index = -1

            for i in range(len(data_barang)):
                if data_barang[i]["kode"] == kode:
                    index = i

            # Jika data tidak ditemukan
            if index == -1:
                print("\nData yang anda cari tidak ada!")

            else:

                # Menampilkan data yang ditemukan
                print("\nData Barang Elektronik")
                tampilkan_tabel([data_barang[index]])

                lanjut = input(
                    "\nLanjutkan pembaruan data? (Ya/Tidak): "
                )

                if lanjut.lower() == "ya":

                    print("\nMasukkan data terbaru")

                    jenis = input("Masukkan Jenis barang      : ")
                    merek = input("Masukkan merek             : ")
                    nama = input("Masukkan Nama elektronik   : ")
                    kondisi = input("Masukkan Kondisi produk    : ")
                    harga = int(input("Masukkan Harga             : "))
                    stok = int(input("Masukkan stok              : "))
                    lokasi = input("Masukkan Lokasi            : ")
                    kode_baru = input("Masukkan kode              : ")

                    # Konfirmasi kode primary key
                    kode_duplikat = False

                    for i in range(len(data_barang)):
                        if i != index and data_barang[i]["kode"] == kode_baru:
                            kode_duplikat = True

                    if kode_duplikat:
                        print("\nKode sudah digunakan!")
                        continue

                    # Menampung data terbaru
                    data_baru = {
                        "kode": kode_baru,
                        "jenis": jenis,
                        "merek": merek,
                        "nama": nama,
                        "kondisi": kondisi,
                        "harga": harga,
                        "stok": stok,
                        "lokasi": lokasi
                    }

                    print("\nData yang akan diperbarui:")
                    tampilkan_tabel([data_baru])

                    perbarui = input(
                        "\nPerbarui data? (Ya/Tidak): "
                    )

                    if perbarui.lower() == "ya":

                        data_barang[index] = data_baru

                        print("\nData berhasil diperbarui!")

                        print("\nDaftar Barang Elektronik")
                        tampilkan_tabel(data_barang)

                    elif perbarui.lower() == "tidak":
                        print("\nKembali ke menu perbarui...")

                    else:
                        print("\nPilihan tidak tersedia!")

                elif lanjut.lower() == "tidak":
                    print("\nKembali ke menu perbarui...")

                else:
                    print("\nPilihan tidak tersedia!")

        # Pilihan 2: Kembali ke menu utama
        elif pilihan == "2":
            print("\nKembali ke menu utama...")
            break



# Function Menu Delete
def menu_delete():

    while True:

        print("\nPilihan menghapus data:")
        print("1. Menghapus data barang elektronik")
        print("2. Kembali ke menu utama")

        pilihan = input("\nMasukkan pilihan menghapus data: ")

        # Pilihan 1: Menghapus data
        if pilihan == "1":

            kode = input("\nMasukkan kode/primary key: ")

            # Mencari data berdasarkan primary key
            index = -1

            for i in range(len(data_barang)):
                if data_barang[i]["kode"] == kode:
                    index = i

            # Jika data tidak ditemukan
            if index == -1:

                print("\nData yang anda cari tidak ada!")

            else:

                # Menampilkan data yang akan dihapus
                print("\nData Barang Elektronik")
                tampilkan_tabel([data_barang[index]])

                # Konfirmasi penghapusan
                hapus = input(
                    "\nHapus data? (Ya/Tidak): "
                )

                if hapus.lower() == "ya":

                    data_barang.pop(index)

                    print("\nData telah berhasil dihapus!")

                    print("\nDaftar Barang Elektronik")
                    tampilkan_tabel(data_barang)

                elif hapus.lower() == "tidak":

                    print("\nData tidak jadi dihapus!")

                else:

                    print("\nPilihan tidak tersedia!")

        # Pilihan 2: Kembali ke menu utama
        elif pilihan == "2":
            print("\nKembali ke menu utama...")
            break




# Keranjang Belanja
keranjang = []

# Function Menampilkan Keranjang
def tampilkan_keranjang():

    print("\n========== KERANJANG BELANJA ==========")

    if len(keranjang) == 0:
        print("Keranjang belanja masih kosong!")

    else:
        print(f'{"Kode":<8} | {"Nama Barang":<20} | {"Harga":<12} | {"Jumlah":<8} | {"Subtotal":<12}')
        print("-" * 85)

        total = 0

        for item in keranjang:
            subtotal = item["harga"] * item["jumlah"]
            total += subtotal

            print(f'{item["kode"]:<8} | {item["nama"]:<20} | {item["harga"]:<12} | {item["jumlah"]:<8} | {subtotal:<12}')

        print("-" * 85)
        print(f"Total Belanja: Rp {total:,}")


# Function Menu Beli
def menu_beli():

    while True:

        print("\n========== MENU BELI ==========")
        print("1. Tambahkan barang ke keranjang")
        print("2. Tampilkan keranjang belanja")
        print("3. Pembayaran")
        print("4. Kembali ke menu utama")

        pilihan = input("\nMasukkan pilihan menu beli: ")

        # Pilihan 1: Menambahkan barang ke keranjang
        if pilihan == "1":

            print("\nDaftar Barang Elektronik")
            tampilkan_tabel(data_barang)

            kode = input("\nMasukkan kode barang yang ingin dibeli: ")

            index = -1

            for i in range(len(data_barang)):
                if data_barang[i]["kode"] == kode:
                    index = i

            if index == -1:
                print("\nData barang tidak ditemukan!")

            else:

                jumlah = int(input("Masukkan jumlah barang yang dibeli: "))

                if jumlah <= 0:
                    print("\nJumlah barang harus lebih dari 0!")

                elif jumlah > data_barang[index]["stok"]:
                    print("\nStok barang tidak mencukupi!")

                else:

                    # Mengecek apakah barang sudah ada di keranjang
                    ditemukan = False

                    for item in keranjang:
                        if item["kode"] == kode:

                            if item["jumlah"] + jumlah <= data_barang[index]["stok"]:
                                item["jumlah"] += jumlah
                                ditemukan = True
                            else:
                                ditemukan = "stok"

                    if ditemukan == "stok":
                        print("\nJumlah melebihi stok yang tersedia!")

                    elif ditemukan == False:

                        barang_beli = {
                            "kode": data_barang[index]["kode"],
                            "nama": data_barang[index]["nama"],
                            "harga": data_barang[index]["harga"],
                            "jumlah": jumlah
                        }

                        keranjang.append(barang_beli)

                    if ditemukan != "stok":
                        print("\nBarang berhasil ditambahkan ke keranjang!")

                    tampilkan_keranjang()

        # Pilihan 2: Menampilkan keranjang
        elif pilihan == "2":

            tampilkan_keranjang()

        # Pilihan 3: Pembayaran
        elif pilihan == "3":

            if len(keranjang) == 0:

                print("\nKeranjang belanja masih kosong!")

            else:

                tampilkan_keranjang()

                # Memasukkan kata sandi
                password_benar = "sedihduitberkurang"

                while True:

                    password = input("\nMasukkan kata sandi: ")

                    if password == password_benar:
                        print("\nKata sandi benar!")
                        break

                    else:
                        print("\nKata sandi salah! Silakan masukkan ulang.")

                # Menghitung total belanja
                total = 0

                for item in keranjang:
                    total += item["harga"] * item["jumlah"]

                print(f"\nTotal pembayaran: Rp {total:,}")

                # Memasukkan uang sampai cukup
                while True:

                    uang = int(input("Masukkan jumlah uang: Rp "))

                    if uang < total:

                        kurang = total - uang

                        print("\nUang Anda tidak mencukupi!")
                        print(f"Uang masih kurang: Rp {kurang:,}")

                    else:

                        kembalian = uang - total

                        print("\nPembayaran berhasil!")
                        print(f"Total belanja : Rp {total:,}")
                        print(f"Uang dibayar  : Rp {uang:,}")
                        print(f"Kembalian     : Rp {kembalian:,}")

                        # Mengurangi stok barang
                        for item in keranjang:

                            for barang in data_barang:

                                if barang["kode"] == item["kode"]:

                                    barang["stok"] -= item["jumlah"]

                        # Mengosongkan keranjang
                        keranjang.clear()

                        print("\nStok barang berhasil diperbarui!")
                        print("Keranjang belanja berhasil dikosongkan!")
                        print("\nTerima kasih telah berbelanja di E-Olshop!")

                        break

        # Pilihan 4: Kembali ke menu utama
        elif pilihan == "4":

            print("\nKembali ke menu utama...")
            break

        else:

            print("\nPilihan tidak tersedia!")




# Menu Utama
# Letakkan perulangan utama di bagian paling bawah setelah semua function.
while True:
    print("\n================================")
    print("       SELAMAT DATANG DI E-OLSHOP")
    print("================================")
    print("\nMenu Utama:")
    print("1. Menu Baca       -> Menampilkan data")
    print("2. Menu Ciptakan   -> Menambahkan data")
    print("3. Menu Perbarui   -> Mengubah data")
    print("4. Menu Hapus      -> Menghapus data")
    print("5. Menu Beli       -> Membeli produk elektronik")
    print("6. Program Keluar")

    menu = input("\nMasukkan angka menu yang ingin dijalankan: ")

    if menu == "1":
        menu_baca()

    elif menu == "2":
        menu_ciptakan()

    elif menu == "3":
        menu_perbarui()

    elif menu == "4":
        menu_delete()

    elif menu == "5":
        menu_beli()

    elif menu == "6":
        print("\nTerima kasih telah menggunakan E-Olshop!")
        break

    else:
        print("\nPilihan tidak tersedia! Silakan pilih menu 1 sampai 6.")