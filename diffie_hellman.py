
def diffie_hellman():
    p = int(input("Enter a prime p: "))
    g = int(input("Enter a primitive root g of p: "))

    a = int(input("Enter Alice's private key (a): "))
    b = int(input("Enter Bob's private key (b): "))

    # Compute public keys
    A = pow(g, a, p)
    B = pow(g, b, p)

    print("\nPublic keys:")
    print("Alice's public key A =", A)
    print("Bob's public key   B =", B)

    # Compute shared secrets
    Ka = pow(B, a, p)
    Kb = pow(A, b, p)

    print("\nShared secret keys:")
    print("Alice's computed K_A =", Ka)
    print("Bob's   computed K_B =", Kb)

    if Ka == Kb:
        print("\n Keys match. Shared secret K =", Ka)
    else:
        print("\n Keys do NOT match. Something went wrong.")

if __name__ == "__main__":
    diffie_hellman()
