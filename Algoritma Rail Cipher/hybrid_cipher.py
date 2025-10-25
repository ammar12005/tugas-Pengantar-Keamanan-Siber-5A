# hybrid_cipher.py
# Kombinasi Rail Fence Cipher + Shift Right Bit
# Berdasarkan: JIKTEKS Vol.03 No.03, 2025

def rail_fence_encrypt(text, key):
    rail = ['' for _ in range(key)]
    dir_down = False
    row = 0

    for ch in text:
        rail[row] += ch
        if row == 0 or row == key - 1:
            dir_down = not dir_down
        row += 1 if dir_down else -1

    return ''.join(rail)


def rail_fence_decrypt(cipher, key):
    rail = [['\n' for _ in range(len(cipher))] for _ in range(key)]
    dir_down = None
    row, col = 0, 0

    for i in range(len(cipher)):
        if row == 0:
            dir_down = True
        if row == key - 1:
            dir_down = False
        rail[row][col] = '*'
        col += 1
        row += 1 if dir_down else -1

    index = 0
    for i in range(key):
        for j in range(len(cipher)):
            if (rail[i][j] == '*') and (index < len(cipher)):
                rail[i][j] = cipher[index]
                index += 1

    result = []
    row, col = 0, 0
    for i in range(len(cipher)):
        if row == 0:
            dir_down = True
        if row == key - 1:
            dir_down = False
        result.append(rail[row][col])
        col += 1
        row += 1 if dir_down else -1

    return ''.join(result)


def shift_right_bit(text, shift=1):
    shifted = []
    for ch in text:
        shifted_val = (ord(ch) >> shift) % 256
        shifted.append(chr(shifted_val))
    return ''.join(shifted)


def shift_left_bit(text, shift=1):
    shifted = []
    for ch in text:
        shifted_val = (ord(ch) << shift) % 256
        shifted.append(chr(shifted_val))
    return ''.join(shifted)


def hybrid_encrypt(plaintext, key=3, shift=1):
    step1 = rail_fence_encrypt(plaintext, key)
    step2 = shift_right_bit(step1, shift)
    return step2


def hybrid_decrypt(ciphertext, key=3, shift=1):
    step1 = shift_left_bit(ciphertext, shift)
    step2 = rail_fence_decrypt(step1, key)
    return step2


if __name__ == "__main__":
    print("=== Aplikasi Enkripsi Teks Hibrida ===")
    print("1. Enkripsi")
    print("2. Dekripsi")
    pilihan = input("Pilih menu (1/2): ")

    teks = input("Masukkan teks: ")
    key = int(input("Masukkan kunci Rail Fence (misal 3): "))
    shift = int(input("Masukkan jumlah Shift Bit (misal 1): "))

    if pilihan == '1':
        hasil = hybrid_encrypt(teks, key, shift)
        print("\nHasil Enkripsi:", hasil.encode('utf-8'))
    elif pilihan == '2':
        hasil = hybrid_decrypt(teks, key, shift)
        print("\nHasil Dekripsi:", hasil)
    else:
        print("Pilihan tidak valid.")
