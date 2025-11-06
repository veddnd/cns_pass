from math import gcd

def modinv(a, m):
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    raise Exception("Modular inverse does not exist")

def chinese_remainder(a, n):
    N = 1
    for ni in n:
        N *= ni
    result = 0
    for ai, ni in zip(a, n):
        Ni = N // ni
        Mi = modinv(Ni, ni)
        result += ai * Ni * Mi
    return result % N, N

# --- Main program ---
k = int(input("Enter number of congruences: "))

a = [int(input(f"Enter a{i+1}: ")) for i in range(k)]
n = [int(input(f"Enter n{i+1}: ")) for i in range(k)]

# Check if moduli are pairwise coprime
ok = True
for i in range(k):
    for j in range(i+1, k):
        if gcd(n[i], n[j]) != 1:
            ok = False

if not ok:
    print("Error: Moduli must be pairwise coprime.")
else:
    x, N = chinese_remainder(a, n)
    print("Smallest non-negative solution:", x)
    print("All solutions: x ≡", x, "(mod", N, ")")
