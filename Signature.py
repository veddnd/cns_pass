from cryptography.hazmat.primitives.asymmetric import dsa
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric.utils import (
    encode_dss_signature,
    decode_dss_signature,
)
from cryptography.exceptions import InvalidSignature


def generate_keys(key_size=2048):
    """Generate a DSA private/public key pair."""
    private_key = dsa.generate_private_key(key_size=key_size)
    public_key = private_key.public_key()
    return private_key, public_key


def sign_message(private_key, message: bytes, hash_algo=hashes.SHA256()):
    """
    Sign a message using DSA private key.
    Returns the raw signature (ASN.1/DER encoded by cryptography).
    """
    signature = private_key.sign(message, hash_algo)
    return signature


def verify_signature(
    public_key, message: bytes, signature: bytes, hash_algo=hashes.SHA256()
):
    """
    Verify signature. Returns True if valid, False if invalid.
    """
    try:
        public_key.verify(signature, message, hash_algo)
        return True
    except InvalidSignature:
        return False


def serialize_public_key(public_key):
    """Return PEM encoded public key for sharing/storing."""
    pem = public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    )
    return pem


def serialize_private_key(private_key, password=None):
    """Return PEM encoded private key. If password provided, key is encrypted."""
    if password:
        enc = serialization.BestAvailableEncryption(password.encode())
    else:
        enc = serialization.NoEncryption()

    pem = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=enc,
    )
    return pem


def dsalgo():

    # 1. Key Generation
    print("Generating DSA key pair (2048 bits)...")
    priv, pub = generate_keys(2048)
    print("Keys generated.\n")

    # 2. Message Signing
    message_text = "This is the message to be signed by Alice."
    message = message_text.encode()
    print("Message:", message_text)
    signature = sign_message(priv, message, hashes.SHA256())
    print("Signature created ({} bytes).\n".format(len(signature)))

    # 3. Verification (correct)
    valid = verify_signature(pub, message, signature, hashes.SHA256())
    print(
        "Verification of original message and signature:",
        "VALID" if valid else "INVALID",
    )

    # 4. Tamper: change message
    tampered_message = "This is the message to be signed by Alice (tampered!).".encode()
    valid_tampered = verify_signature(pub, tampered_message, signature, hashes.SHA256())
    print(
        "Verification after message tampering:",
        "VALID" if valid_tampered else "INVALID (expected)",
    )

    # 5. Tamper: change signature (flip a byte)
    sig_list = bytearray(signature)
    sig_list[0] ^= 0x01  # flip least significant bit in first byte
    tampered_sig = bytes(sig_list)
    valid_sig_tampered = verify_signature(pub, message, tampered_sig, hashes.SHA256())
    print(
        "Verification after signature tampering:",
        "VALID" if valid_sig_tampered else "INVALID (expected)",
    )

if __name__ == "__main__":
    dsalgo()
