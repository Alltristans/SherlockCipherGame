def create_playfair_matrix(key):
    """
    Membuat matriks Playfair 5x5 dari kata kunci.
    Huruf J diganti dengan I. Duplikat dihapus.
    """
    key = key.upper().replace('J', 'I')
    alphabet = 'ABCDEFGHIKLMNOPQRSTUVWXYZ'  # Alfabet tanpa J
    used_chars = []
    for char in key:
        if char.isalpha() and char not in used_chars:
            used_chars.append(char)
    for char in alphabet:
        if char not in used_chars:
            used_chars.append(char)
    # Membentuk matriks 5×5
    matrix = [used_chars[i*5:(i+1)*5] for i in range(5)]
    return matrix

def find_position(matrix, char):
    """
    Mencari posisi (baris, kolom) huruf dalam matriks.
    """
    for i in range(5):
        for j in range(5):
            if matrix[i][j] == char:
                return i, j
    return None

def prepare_text(text):
    """
    Menghapus spasi, mengganti J→I dan mengelompokkan teks menjadi digraf.
    Jika ada huruf kembar dalam digraf atau jumlah huruf ganjil, sisipkan 'X'.
    """
    text = text.upper().replace('J', 'I')
    text = ''.join(filter(str.isalpha, text))  # hapus non‑huruf
    prepared = ''
    i = 0
    while i < len(text):
        char1 = text[i]
        if i + 1 < len(text):
            char2 = text[i + 1]
            if char1 == char2:
                prepared += char1 + 'X'
                i += 1
            else:
                prepared += char1 + char2
                i += 2
        else:
            prepared += char1 + 'X'
            i += 1
    return prepared


def remove_padding_x(text):
    """
    Menghapus padding 'X' yang disisipkan saat enkripsi:
    - Hilangkan 'X' di antara dua huruf sama (filler untuk double letter)
    - Hilangkan 'X' di akhir teks jika menjadi padding ganjil
    """
    cleaned = []
    for i, ch in enumerate(text):
        if ch == 'X':
            prev = cleaned[-1] if cleaned else None
            nxt = text[i + 1] if i + 1 < len(text) else None
            if prev is not None and prev == nxt:
                continue
        cleaned.append(ch)

    if cleaned and cleaned[-1] == 'X':
        cleaned = cleaned[:-1]

    return ''.join(cleaned)

def playfair_encrypt(plaintext, key):
    """
    Mengenkripsi plaintext menggunakan sandi Playfair.
    """
    matrix = create_playfair_matrix(key)
    prepared = prepare_text(plaintext)
    ciphertext = ''
    for i in range(0, len(prepared), 2):
        char1, char2 = prepared[i], prepared[i+1]
        row1, col1 = find_position(matrix, char1)
        row2, col2 = find_position(matrix, char2)
        if row1 == row2:  # baris sama – geser satu kolom ke kanan
            ciphertext += matrix[row1][(col1 + 1) % 5]
            ciphertext += matrix[row2][(col2 + 1) % 5]
        elif col1 == col2:  # kolom sama – geser satu baris ke bawah
            ciphertext += matrix[(row1 + 1) % 5][col1]
            ciphertext += matrix[(row2 + 1) % 5][col2]
        else:  # membentuk persegi
            ciphertext += matrix[row1][col2]
            ciphertext += matrix[row2][col1]
    return ciphertext

def playfair_decrypt(ciphertext, key):
    """
    Mendekripsi ciphertext menggunakan sandi Playfair.
    """
    matrix = create_playfair_matrix(key)
    plaintext = ''
    for i in range(0, len(ciphertext), 2):
        char1, char2 = ciphertext[i], ciphertext[i+1]
        row1, col1 = find_position(matrix, char1)
        row2, col2 = find_position(matrix, char2)
        if row1 == row2:  # baris sama – geser satu kolom ke kiri
            plaintext += matrix[row1][(col1 - 1) % 5]
            plaintext += matrix[row2][(col2 - 1) % 5]
        elif col1 == col2:  # kolom sama – geser satu baris ke atas
            plaintext += matrix[(row1 - 1) % 5][col1]
            plaintext += matrix[(row2 - 1) % 5][col2]
        else:  # membentuk persegi
            plaintext += matrix[row1][col2]
            plaintext += matrix[row2][col1]
    return remove_padding_x(plaintext)

def display_matrix(matrix):
    """
    Menampilkan matriks Playfair dalam format yang rapi.
    """
    print("\n╔═══════════════════════╗")
    print("║  PLAYFAIR MATRIX 5x5  ║")
    print("╠═══════════════════════╣")
    for row in matrix:
        print("║  " + "  ".join(row) + "  ║")
    print("╚═══════════════════════╝\n")
