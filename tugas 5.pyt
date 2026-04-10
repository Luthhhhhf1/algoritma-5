def input_matriks(baris, kolom, nama):
    print(f"\nInput Matriks {nama}")
    matriks = []
    for i in range(baris):
        while True:
            row = list(map(int, input(f"Baris {i+1}: ").split()))
            if len(row) == kolom:
                matriks.append(row)
                break
            else:
                print(f"Jumlah angka harus {kolom}!")
    return matriks


def tampilkan(m):
    for row in m:
        print(row)


def penjumlahan(A, B, baris, kolom):
    hasil = []
    for i in range(baris):
        row = []
        for j in range(kolom):
            row.append(A[i][j] + B[i][j])
        hasil.append(row)
    return hasil


def pengurangan(A, B, baris, kolom):
    hasil = []
    for i in range(baris):
        row = []
        for j in range(kolom):
            row.append(A[i][j] - B[i][j])
        hasil.append(row)
    return hasil


def perkalian(A, B, baris, kolom):
    hasil = []
    for i in range(baris):
        row = []
        for j in range(kolom):
            total = 0
            for k in range(kolom):
                total += A[i][k] * B[k][j]
            row.append(total)
        hasil.append(row)
    return hasil


# Program utama
while True:
    print("\n=== MENU OPERASI MATRIKS ===")
    print("1. Penjumlahan")
    print("2. Pengurangan")
    print("3. Perkalian")
    print("4. Exit")

    pilihan = input("Pilih menu (1-4): ")

    if pilihan == "4":
        print("Program selesai.")
        break

    if pilihan in ["1", "2", "3"]:
        baris = int(input("Masukkan jumlah baris: "))
        kolom = int(input("Masukkan jumlah kolom: "))

        A = input_matriks(baris, kolom, "A")
        B = input_matriks(baris, kolom, "B")

        if pilihan == "1":
            hasil = penjumlahan(A, B, baris, kolom)
            print("\nHasil Penjumlahan:")
            tampilkan(hasil)

        elif pilihan == "2":
            hasil = pengurangan(A, B, baris, kolom)
            print("\nHasil Pengurangan:")
            tampilkan(hasil)

        elif pilihan == "3":
            hasil = perkalian(A, B, baris, kolom)
            print("\nHasil Perkalian:")
            tampilkan(hasil)

    else:
        print("Pilihan tidak valid!")
