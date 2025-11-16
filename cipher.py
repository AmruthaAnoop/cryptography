import numpy as np

# Helper functions
def mod_inverse(a, m):
    for i in range(1, m):
        if (a * i) % m == 1:
            return i
    raise ValueError(f"No modular inverse for {a} under mod {m}")

def matrix_mod_inv(matrix, mod):
    det = int(np.round(np.linalg.det(matrix)))
    det_inv = mod_inverse(det % mod, mod)
    adjugate = np.round(det * np.linalg.inv(matrix)).astype(int)
    return (det_inv * adjugate) % mod

def text_to_numbers(text):
    return [ord(char) - ord('A') for char in text.upper() if char.isalpha()]

def numbers_to_text(numbers):
    return ''.join(chr((num % 26) + ord('A')) for num in numbers)

def pad_text(text):
    return text if len(text) % 2 == 0 else text + 'X'

# Encryption
def encrypt(plaintext, key_matrix):
    plaintext = pad_text(plaintext.upper())
    nums = text_to_numbers(plaintext)
    ciphertext = []
    for i in range(0, len(nums), 2):
        pair = np.array(nums[i:i+2])
        result = key_matrix.dot(pair) % 26
        ciphertext.extend(result)
    return numbers_to_text(ciphertext)

# Decryption
def decrypt(ciphertext, key_matrix):
    nums = text_to_numbers(ciphertext)
    inv_key = matrix_mod_inv(key_matrix, 26)
    plaintext = []
    for i in range(0, len(nums), 2):
        pair = np.array(nums[i:i+2])
        result = inv_key.dot(pair) % 26
        plaintext.extend(result)
    return numbers_to_text(plaintext)

if __name__ == "__main__":
    key_matrix = np.array([[3, 3], [2, 5]])  # Must be invertible mod 26
    plaintext = "HELLO"

    ciphertext = encrypt(plaintext, key_matrix)
    decrypted = decrypt(ciphertext, key_matrix)

    print("Plaintext: ", plaintext)
    print("Encrypted: ", ciphertext)
    print("Decrypted: ", decrypted)
