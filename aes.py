from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

# Step 1: Generate Key
key = get_random_bytes(16)  # 128-bit key

# Step 2: Initialize Cipher
cipher = AES.new(key, AES.MODE_EAX)

# Step 3: Encrypt Data
data = input("Enter data to encrypt: ").encode()
ciphertext, tag = cipher.encrypt_and_digest(data)

print("Original Data:", data.decode())
print("Ciphertext:", ciphertext)

# Step 4: Decrypt Data
cipher_dec = AES.new(key, AES.MODE_EAX, nonce=cipher.nonce)
plaintext = cipher_dec.decrypt_and_verify(ciphertext, tag)

print("Decrypted Data:", plaintext.decode())
