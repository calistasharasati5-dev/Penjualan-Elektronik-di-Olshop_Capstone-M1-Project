# Welcome to E-Olshop

# Main Menu:
# 1. Read Menu -> Display data
# 2. Create Menu -> Add data
# 3. Update Menu -> Edit data
# 4. Delete Menu -> Delete data
# 5. Purchase Menu -> Buy electronic products 
# 6. Exit Program

# Enter the menu number you want to run: 1

# Data display options:

# 1. Display all data 
# (Display the data if available. Otherwise, show a message that no data is available and return to the Read Menu.)

# Output: display all data
# Electronic Products List
# Product type      | Brand         | Product name          | Condition             | Price         | Stock | Location
# Smartphone        | ELLPA         | ELLPA Zphone          | Baru                  | 1500000       | 5     | Jakarta
# Smart TV          | Sumsang       | TV Sumsang ULED       | Baru                  | 7899000       | 10    | Jakarta
# Laptop            | Occlus        | Digibook Occlus       | Bekas                 | 26600000      | 25    | Jakarta

# 2. Display data by code/primary key 
# (If no data is available, show a message and return to the Read Menu.
# If data is available, ask the user to enter the primary key. 
# If the entered primary key does not exist, show a message and return to the Read Menu. 
# If the entered primary key exists, display the matching data.)

# Output: display data by primary key
# Electronic Products List
# Code      | Product type      | Brand         | Product name          | Condition             | Price         | Stock | Location
# 001       | Smartphone        | ELLPA         | ELLPA Zphone          | New                   | 1500000       | 5     | Jakarta
# 002       | Smart TV          | Sumsang       | TV Sumsang ULED       | New                   | 7899000       | 10    | Jakarta
# 003       | Laptop            | Occlus        | Digibook Occlus       | Second                | 26600000      | 25    | Jakarta

# 3. Return to the main menu


# Enter the menu number you want to run: 2

# Data display options:

# 1. Enter a code/primary key
# If a duplicate code is found, display "Data already exists" and return to the Create Menu.
# If the code is not duplicated, ask the user to enter the product details and display the data to be saved.
# Ask whether to save the data (Yes/No). If Yes, show a success message. If No, return to the Create Menu.

# Data to be added
# Enter code/primary key: 004
# Enter product type: Camera
# Enter brand: Ynos
# Enter product name: CAM360 4K
# Enter product condition: Second
# Enter price: 350000
# Enter stock: 6
# Enter location: Jakarta

# Output
# Electronic Products List
# Code      | Product type      | Brand         | Product name          | Condition             | Price         | Stock | Location
# 001       | Smartphone        | ELLPA         | ELLPA Zphone          | New                   | 1500000       | 5     | Jakarta
# 002       | Smart TV          | Sumsang       | TV Sumsang ULED       | New                   | 7899000       | 10    | Jakarta
# 003       | Laptop            | Occlus        | Digibook Occlus       | Second                | 26600000      | 25    | Jakarta
# 004       | Kamera            | Ynos          | CAM360 4K             | Second                | 350000        | 6     | Jakarta

# 2. Kembali ke menu utama


# Enter the menu number you want to run: 3

# Update options:

# 1. Enter a code/primary key
# If the data cannot be found, show a message and return to the Update Menu.
# If the data is found, display it by code/primary key and ask whether to continue updating (Yes/No).
# Enter product type:
# Enter brand:
# Enter product name:
# Enter product condition:
# Enter price:
# Enter stock:
# Enter location:
# Enter code:
# Update data (Yes/No). If Yes, show a success message. If No, return to the Update Menu.

# 2. Kembali ke menu utama

# Example of updated product data
# Enter product type: Headphone
# Enter brand: LBJ
# Enter product name: LBJ Tune 600NC
# Enter product condition: New
# Enter price: 932000
# Enter stock: 2
# Enter location: Jakarta
# Enter code: 002


# Enter the menu number you want to run: 4

# Delete options:

# 1. Enter a code/primary key
# If the data cannot be found, show a message and return to the Delete Menu.
# If the data is found, display the delete confirmation option.
# Enter the code of the data you want to delete:
# Delete data (Yes/No). If Yes, show a success message. If No, return to the Delete Menu.

# 2. Kembali ke menu utama


# Enter the menu number you want to run: 5

# During the purchase process, display a shopping cart.
# Before payment, ask the user to enter the password. If it is incorrect, ask the user to try again.
# Password: sedihduitberkurang
# If the payment is less than the total purchase amount, ask the user to enter the payment again until it is sufficient.
# After the purchase, reduce the stock of the purchased products and clear the shopping cart.


# Program implementation

# Define the data and functions first.

# Electronic product data
data_barang = [
    {
        "kode": "001",
        "jenis": "Smartphone",
        "merek": "ELLPA",
        "nama": "ELLPA Zphone",
        "kondisi": "New",
        "harga": 1500000,
        "stok": 5,
        "lokasi": "Jakarta"
    },
    {
        "kode": "002",
        "jenis": "Smart TV",
        "merek": "Sumsang",
        "nama": "TV Sumsang ULED",
        "kondisi": "New",
        "harga": 7899000,
        "stok": 10,
        "lokasi": "Jakarta"
    },
    {
        "kode": "003",
        "jenis": "Laptop",
        "merek": "Occlus",
        "nama": "Digibook Occlus",
        "kondisi": "Second",
        "harga": 26600000,
        "stok": 25,
        "lokasi": "Jakarta"
    }
]


# Function to display the table (1)
def tampilkan_tabel(data):

    print("-" * 120)
    print(f'{"Code":<8} | {"Product type":<15} | {"Brand":<12} | {"Product name":<20} | {"Condition":<10} | {"Price":<12} | {"Stock":<5} | {"Location":<10}')
    print("-" * 120)

    for barang in data:
        print(f'{barang["kode"]:<8} | {barang["jenis"]:<15} | {barang["merek"]:<12} | {barang["nama"]:<20} | {barang["kondisi"]:<10} | {barang["harga"]:<12} | {barang["stok"]:<5} | {barang["lokasi"]:<10}')

    print("-" * 120)


# Read Menu Function
def menu_baca():

    while True:
        print("\nData display options:")
        print("1. Display all data")
        print("2. Display data by code/primary key")
        print("3. Return to the main menu")

        pilihan = input("\nEnter your data display option: ")

        # Option 1: Display all data
        if pilihan == "1":

            if len(data_barang) > 0:
                print("\nElectronic Products List")
                tampilkan_tabel(data_barang)

            else:
                print("\nNo data available!")

        # Option 2: Display data by primary key
        elif pilihan == "2":

            if len(data_barang) > 0:

                kode = input("\nEnter code/primary key: ")

                hasil = []

                for barang in data_barang:
                    if barang["kode"] == kode:
                        hasil.append(barang)

                if len(hasil) > 0:
                    print("\nElectronic Product Data")
                    tampilkan_tabel(hasil)

                else:
                    print("\nNo data available!")

            else:
                print("\nNo data available!")

        # Option 3: Return to the main menu
        elif pilihan == "3":
            print("\nReturning to the main menu...")
            break




# Create Menu Function (2)
def menu_ciptakan():

    while True:

        print("\nCreate Data Options:")
        print("1. Add electronic product data")
        print("2. Return to the main menu")

        pilihan = input("\nEnter your create option: ")

        # Option 1: Add data
        if pilihan == "1":

            kode = input("\nEnter code/primary key: ")

            # Mengecek primary key
            data_sama = False

            for barang in data_barang:
                if barang["kode"] == kode:
                    data_sama = True

            if data_sama:
                print("\nData already exists!")

            else:

                print("\nEnter the new product details")

                jenis = input("Enter product type          : ")
                merek = input("Enter brand                 : ")
                nama = input("Enter product name          : ")
                kondisi = input("Enter product condition     : ")
                harga = int(input("Enter price                 : "))
                stok = int(input("Enter stock                 : "))
                lokasi = input("Enter location              : ")

                # Store the new data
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

                print("\nData to be saved:")
                tampilkan_tabel([data_baru])

                simpan = input("\nDo you want to save the data? (Yes/No): ")

                if simpan.lower() == "yes":

                    data_barang.append(data_baru)

                    print("\nData saved successfully!")

                    print("\nElectronic Products List")
                    tampilkan_tabel(data_barang)

                elif simpan.lower() == "no":

                    print("\nData was not saved!")

                else:
                    print("\nInvalid option!")

        # Option 2: Return to the main menu
        elif pilihan == "2":
             print("\nReturning to the main menu...")
             break





# Update Menu Function (3)
def menu_perbarui():

    while True:

        print("\nUpdate Data Options:")
        print("1. Update electronic product data")
        print("2. Return to the main menu")

        pilihan = input("\nEnter your update option: ")

        # Option 1: Update data
        if pilihan == "1":

            kode = input("\nEnter code/primary key: ")

            # Find data by primary key
            index = -1

            for i in range(len(data_barang)):
                if data_barang[i]["kode"] == kode:
                    index = i

            # If the data is not found
            if index == -1:
                print("\nThe data you are looking for was not found!")

            else:

                # Display the found data
                print("\nElectronic Product Data")
                tampilkan_tabel([data_barang[index]])

                lanjut = input(
                    "\nContinue updating the data? (Yes/No): "
                )

                if lanjut.lower() == "yes":

                    print("\nEnter the updated product details")

                    jenis = input("Enter product type          : ")
                    merek = input("Enter brand                 : ")
                    nama = input("Enter product name          : ")
                    kondisi = input("Enter product condition     : ")
                    harga = int(input("Enter price                 : "))
                    stok = int(input("Enter stock                 : "))
                    lokasi = input("Enter location              : ")
                    kode_baru = input("Enter code                  : ")

                    # Check for duplicate primary keys
                    kode_duplikat = False

                    for i in range(len(data_barang)):
                        if i != index and data_barang[i]["kode"] == kode_baru:
                            kode_duplikat = True

                    if kode_duplikat:
                        print("\nThis code is already in use!")
                        continue

                    # Store the updated data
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

                    print("\nData to be updated:")
                    tampilkan_tabel([data_baru])

                    perbarui = input(
                        "\nUpdate the data? (Yes/No): "
                    )

                    if perbarui.lower() == "yes":

                        data_barang[index] = data_baru

                        print("\nData updated successfully!")

                        print("\nElectronic Products List")
                        tampilkan_tabel(data_barang)

                    elif perbarui.lower() == "no":
                        print("\nReturning to the Update Menu...")

                    else:
                        print("\nInvalid option!")

                elif lanjut.lower() == "no":
                    print("\nReturning to the Update Menu...")

                else:
                    print("\nInvalid option!")

        # Option 2: Return to the main menu
        elif pilihan == "2":
             print("\nReturning to the main menu...")
             break



# Delete Menu Function
def menu_delete():

    while True:

        print("\nDelete Data Options:")
        print("1. Delete electronic product data")
        print("2. Return to the main menu")

        pilihan = input("\nEnter your delete option: ")

        # Option 1: Delete data
        if pilihan == "1":

            kode = input("\nEnter code/primary key: ")

            # Find data by primary key
            index = -1

            for i in range(len(data_barang)):
                if data_barang[i]["kode"] == kode:
                    index = i

            # If the data is not found
            if index == -1:

                print("\nThe data you are looking for was not found!")

            else:

                # Display the data to be deleted
                print("\nElectronic Product Data")
                tampilkan_tabel([data_barang[index]])

                # Confirm deletion
                hapus = input(
                    "\nDelete this data? (Yes/No): "
                )

                if hapus.lower() == "yes":

                    data_barang.pop(index)

                    print("\nData deleted successfully!")

                    print("\nElectronic Products List")
                    tampilkan_tabel(data_barang)

                elif hapus.lower() == "no":

                    print("\nData was not deleted!")

                else:

                    print("\nInvalid option!")

        # Option 2: Return to the main menu
        elif pilihan == "2":

            print("\nReturning to the main menu...")
            break




# Shopping Cart
keranjang = []

# Function to display the shopping cart
def tampilkan_keranjang():

    print("\n========== SHOPPING CART ==========")

    if len(keranjang) == 0:
        print("The shopping cart is empty!")

    else:
        print(f'{"Code":<8} | {"Product Name":<20} | {"Price":<12} | {"Quantity":<8} | {"Subtotal":<12}')
        print("-" * 85)

        total = 0

        for item in keranjang:
            subtotal = item["harga"] * item["jumlah"]
            total += subtotal

            print(f'{item["kode"]:<8} | {item["nama"]:<20} | {item["harga"]:<12} | {item["jumlah"]:<8} | {subtotal:<12}')

        print("-" * 85)
        print(f"Total Purchase: Rp {total:,}")


# Purchase Menu Function
def menu_beli():

    while True:

        print("\n========== PURCHASE MENU ==========")
        print("1. Add product to cart")
        print("2. Display shopping cart")
        print("3. Checkout")
        print("4. Return to the main menu")

        pilihan = input("\nEnter your purchase menu option: ")

        # Option 1: Add a product to the cart
        if pilihan == "1":

            print("\nElectronic Products List")
            tampilkan_tabel(data_barang)

            kode = input("\nEnter the code of the product you want to buy: ")

            index = -1

            for i in range(len(data_barang)):
                if data_barang[i]["kode"] == kode:
                    index = i

            if index == -1:
                print("\nProduct not found!")

            else:

                jumlah = int(input("Enter the quantity to purchase: "))

                if jumlah <= 0:
                    print("\nQuantity must be greater than 0!")

                elif jumlah > data_barang[index]["stok"]:
                    print("\nInsufficient product stock!")

                else:

                    # Check whether the product is already in the cart
                    ditemukan = False

                    for item in keranjang:
                        if item["kode"] == kode:

                            if item["jumlah"] + jumlah <= data_barang[index]["stok"]:
                                item["jumlah"] += jumlah
                                ditemukan = True
                            else:
                                ditemukan = "stok"

                    if ditemukan == "stok":
                        print("\nThe quantity exceeds the available stock!")

                    elif ditemukan == False:

                        barang_beli = {
                            "kode": data_barang[index]["kode"],
                            "nama": data_barang[index]["nama"],
                            "harga": data_barang[index]["harga"],
                            "jumlah": jumlah
                        }

                        keranjang.append(barang_beli)

                    if ditemukan != "stok":
                        print("\nProduct successfully added to the cart!")

                    tampilkan_keranjang()

        # Option 2: Display the shopping cart
        elif pilihan == "2":

            tampilkan_keranjang()

        # Option 3: Checkout
        elif pilihan == "3":

            if len(keranjang) == 0:

                print("\nKeranjang belanja masih kosong!")

            else:

                tampilkan_keranjang()

                # Enter the password
                password_benar = "sedihduitberkurang"

                while True:

                    password = input("\nEnter password: ")

                    if password == password_benar:
                        print("\nCorrect password!")
                        break

                    else:
                        print("\nIncorrect password! Please try again.")

                # Calculate the total purchase amount
                total = 0

                for item in keranjang:
                    total += item["harga"] * item["jumlah"]

                print(f"\nTotal payment: Rp {total:,}")

                # Enter payment until the amount is sufficient
                while True:

                    uang = int(input("Enter payment amount: Rp "))

                    if uang < total:

                        kurang = total - uang

                        print("\nYour payment is insufficient!")
                        print(f"Remaining amount due: Rp {kurang:,}")

                    else:

                        kembalian = uang - total

                        print("\nPayment successful!")
                        print(f"Total purchase : Rp {total:,}")
                        print(f"Amount paid   : Rp {uang:,}")
                        print(f"Change        : Rp {kembalian:,}")

                        # Reduce product stock
                        for item in keranjang:

                            for barang in data_barang:

                                if barang["kode"] == item["kode"]:

                                    barang["stok"] -= item["jumlah"]

                        # Clear the shopping cart
                        keranjang.clear()

                        print("\nProduct stock updated successfully!")
                        print("Shopping cart cleared successfully!")
                        print("\nThank you for shopping at E-Olshop!")

                        break

        # Option 4: Return to the main menu
        elif pilihan == "4":

            print("\nReturning to the main menu...")
            break

        else:

            print("\nInvalid option!")



# Main Menu
# Place the main loop at the bottom, after all function definitions.
while True:
    print("\n================================")
    print("          WELCOME TO E-OLSHOP")
    print("================================")
    print("\nMain Menu:")
    print("1. Read Menu       -> Display data")
    print("2. Create Menu     -> Add data")
    print("3. Update Menu     -> Edit data")
    print("4. Delete Menu     -> Delete data")
    print("5. Purchase Menu   -> Buy electronic products")
    print("6. Exit Program")

    menu = input("\nEnter the menu number you want to run: ")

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
        print("\nThank you for using E-Olshop!")
        break

    else:
        print("\nInvalid option! Please choose a menu from 1 to 6.")
