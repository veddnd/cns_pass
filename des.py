from Crypto.Cipher import DES


def pad(text):
    while len(text) % 8 != 0:
        text += " "
    return text


plaintext = input("Enter plaintext: ")
key = input("Enter 8-character key (64-bit): ")

if len(key) != 8:
    raise ValueError("Key must be exactly 8 characters long.")

des = DES.new(key.encode(), DES.MODE_ECB)

# Encrypt
padded_text = pad(plaintext)
ciphertext = des.encrypt(padded_text.encode())

print("\nEncrypted Ciphertext (Hex):", ciphertext.hex().upper())

# Decrypt
decrypted_text = des.decrypt(ciphertext).decode().rstrip()
print("Decrypted Plaintext:", decrypted_text)
