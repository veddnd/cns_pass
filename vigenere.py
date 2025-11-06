def char_to_num(c):
    return ord(c.upper()) - ord('A')

def num_to_char(n):
    return chr(n % 26 + ord('A'))

def repeat_keyword(keyword, length):
    return (keyword * (length // len(keyword) + 1))[:length].upper()

def encrypt(plain, keyword):
    plain = plain.upper()
    key = repeat_keyword(keyword, len(plain))
    cipher = ""
    for p, k in zip(plain, key):
        if p.isalpha():
            c = (char_to_num(p) + char_to_num(k)) % 26
            cipher += num_to_char(c)
        else:
            cipher += p
    return cipher

def decrypt(cipher, keyword):
    cipher = cipher.upper()
    key = repeat_keyword(keyword, len(cipher))
    plain = ""
    for c, k in zip(cipher, key):
        if c.isalpha():
            p = (char_to_num(c) - char_to_num(k)) % 26
            plain += num_to_char(p)
        else:
            plain += c
    return plain

if __name__ == "__main__":
    plain = input("Enter plaintext: ")
    keyword = input("Enter keyword: ")
    cipher = encrypt(plain, keyword)
    print("Encrypted:", cipher)
    decrypted = decrypt(cipher, keyword)
    print("Decrypted:", decrypted)