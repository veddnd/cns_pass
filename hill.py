def char_to_num(c):
    return ord(c.upper()) - ord('A')

def num_to_char(n):
    return chr(n % 26 + ord('A'))

def encrypt(plain, key):
    p1, p2 = char_to_num(plain[0]), char_to_num(plain[1])
    k11, k12, k21, k22 = key[0][0], key[0][1], key[1][0], key[1][1]
    c1 = (k11 * p1 + k12 * p2) % 26
    c2 = (k21 * p1 + k22 * p2) % 26
    return num_to_char(c1) + num_to_char(c2)

def modinv(a, m):
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None

def decrypt(cipher, key):
    c1, c2 = char_to_num(cipher[0]), char_to_num(cipher[1])
    k11, k12, k21, k22 = key[0][0], key[0][1], key[1][0], key[1][1]
    det = (k11 * k22 - k12 * k21) % 26
    det_inv = modinv(det, 26)
    if det_inv is None:
        raise ValueError("Key matrix not invertible mod 26")
    
    # Adjugate matrix
    inv_key = [
        [( k22 * det_inv) % 26, (-k12 * det_inv) % 26],
        [(-k21 * det_inv) % 26, ( k11 * det_inv) % 26]
    ]
    p1 = (inv_key[0][0] * c1 + inv_key[0][1] * c2) % 26
    p2 = (inv_key[1][0] * c1 + inv_key[1][1] * c2) % 26
    return num_to_char(p1) + num_to_char(p2)

if __name__ == "__main__":
    key = [[3, 3], [2, 5]]
    plain = input("Enter 2-letter plaintext: ").upper()
    cipher = encrypt(plain, key)
    print("Encrypted:", cipher)
    decrypted = decrypt(cipher, key)
    print("Decrypted:", decrypted)