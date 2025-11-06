import string

def prepare_text(text):
    text = text.upper().replace('J', 'I')
    text = ''.join([c for c in text if c in string.ascii_uppercase])
    prepared = ""
    i = 0
    while i < len(text):
        a = text[i]
        b = text[i+1] if i+1 < len(text) else 'X'
        if a == b:
            prepared += a + 'X'
            i += 1
        else:
            prepared += a + b
            i += 2
    if len(prepared) % 2 != 0:
        prepared += 'X'
    return prepared

def generate_key_matrix(key):
    key = key.upper().replace('J', 'I')
    matrix = []
    used = set()
    for c in key:
        if c in string.ascii_uppercase and c not in used:
            matrix.append(c)
            used.add(c)
    for c in string.ascii_uppercase:
        if c == 'J':
            continue
        if c not in used:
            matrix.append(c)
            used.add(c)
    return [matrix[i*5:(i+1)*5] for i in range(5)]

def find_position(matrix, ch):
    for r in range(5):
        for c in range(5):
            if matrix[r][c] == ch:
                return r, c
    return -1, -1

def playfair_encrypt(plaintext, key):
    matrix = generate_key_matrix(key)
    prepared = prepare_text(plaintext)
    ciphertext = ""
    for i in range(0, len(prepared), 2):
        a, b = prepared[i], prepared[i+1]
        r1, c1 = find_position(matrix, a)
        r2, c2 = find_position(matrix, b)
        if r1 == r2:
            ciphertext += matrix[r1][(c1+1)%5]
            ciphertext += matrix[r2][(c2+1)%5]
        elif c1 == c2:
            ciphertext += matrix[(r1+1)%5][c1]
            ciphertext += matrix[(r2+1)%5][c2]
        else:
            ciphertext += matrix[r1][c2]
            ciphertext += matrix[r2][c1]
    return ciphertext

def playfair_decrypt(ciphertext, key):
    matrix = generate_key_matrix(key)
    plaintext = ""
    for i in range(0, len(ciphertext), 2):
        a, b = ciphertext[i], ciphertext[i+1]
        r1, c1 = find_position(matrix, a)
        r2, c2 = find_position(matrix, b)
        if r1 == r2:
            plaintext += matrix[r1][(c1-1)%5]
            plaintext += matrix[r2][(c2-1)%5]
        elif c1 == c2:
            plaintext += matrix[(r1-1)%5][c1]
            plaintext += matrix[(r2-1)%5][c2]
        else:
            plaintext += matrix[r1][c2]
            plaintext += matrix[r2][c1]
    return plaintext

if __name__ == "__main__":
    key = input("Enter key: ")
    plaintext = input("Enter plaintext: ")
    cipher = playfair_encrypt(plaintext, key)
    print("Encrypted:", cipher)
    plain = playfair_decrypt(cipher, key)
    print("Decrypted:", plain)