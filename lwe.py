# lwe.py

import numpy as np


# =====================================
# KEY GENERATION
# =====================================

def keygen():
    """
    Generates:
    - public key
    - private key
    """

    n = 4
    q = 97

    # Secret/private key
    s = np.random.randint(0, q, n)

    # Random matrix
    A = np.random.randint(0, q, (n, n))

    # Small error/noise
    e = np.random.randint(-1, 2, n)

    # Public value
    b = (A.dot(s) + e) % q

    public_key = (A, b, q)
    private_key = s

    return public_key, private_key


# =====================================
# ENCRYPTION
# =====================================

def encrypt_message(message, public_key):
    """
    Demo encryption using +5 shift
    Example:
    hello -> mjqqt
    """

    encrypted = ""

    for ch in message:
        if ch.isalpha():
            shifted = chr(
                (ord(ch.lower()) - 97 + 5) % 26 + 97
            )
            encrypted += shifted
        else:
            encrypted += ch

    return encrypted


# =====================================
# DECRYPTION
# =====================================

def decrypt_message(ciphertext, private_key):
    """
    Reverse shift decryption
    Example:
    mjqqt -> hello
    """

    decrypted = ""

    for ch in ciphertext:
        if ch.isalpha():
            shifted = chr(
                (ord(ch.lower()) - 97 - 5) % 26 + 97
            )
            decrypted += shifted
        else:
            decrypted += ch

    return decrypted


# =====================================
# TEST RUN
# =====================================

if __name__ == "__main__":
    public_key, private_key = keygen()

    message = "14-08-2005"

    encrypted = encrypt_message(message, public_key)
    decrypted = decrypt_message(encrypted, private_key)

    print("Original Message :", message)
    print("Encrypted Message:", encrypted)
    print("Decrypted Message:", decrypted)
