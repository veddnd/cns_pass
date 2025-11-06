#include <iostream>
#include <cmath>
using namespace std;

// Function to compute gcd
int gcd(int a, int b) {
    if (b == 0)
        return a;
    return gcd(b, a % b);
}

// Function to compute (base^exp) % mod
long long mod_pow(long long base, long long exp, long long mod) {
    long long result = 1;
    base = base % mod;
    while (exp > 0) {
        if (exp % 2 == 1)
            result = (result * base) % mod;
        exp = exp >> 1;
        base = (base * base) % mod;
    }
    return result;
}

// Main RSA demonstration
int main() {
    // Step 1: Choose two prime numbers (small for demo)
    int p = 61;
    int q = 53;

    // Step 2: Compute n and phi
    int n = p * q;
    int phi = (p - 1) * (q - 1);

    // Step 3: Choose public key e such that 1 < e < phi and gcd(e, phi) = 1
    int e = 17;

    // Step 4: Compute private key d such that (d * e) % phi = 1
    int d = 0;
    for (int i = 1; i < phi; i++) {
        if ((e * i) % phi == 1) {
            d = i;
            break;
        }
    }

    cout << "Public Key: (" << e << ", " << n << ")\n";
    cout << "Private Key: (" << d << ", " << n << ")\n";

    // Step 5: Encryption
    int message;
    cout << "\nEnter message (as number): ";
    cin >> message;

    long long encrypted = mod_pow(message, e, n);
    cout << "Encrypted message: " << encrypted << endl;

    // Step 6: Decryption
    long long decrypted = mod_pow(encrypted, d, n);
    cout << "Decrypted message: " << decrypted << endl;

    return 0;
}
