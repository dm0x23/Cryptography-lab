import socket

def mod_inverse(a, m=26):
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    raise ValueError("Key matrix is not invertible modulo 26")

def decrypt_hill(ciphertext, key):
    det = (key[0][0] * key[1][1] - key[0][1] * key[1][0]) % 26
    det_inv = mod_inverse(det, 26)

    inv_key = [
        [(key[1][1] * det_inv) % 26, (-key[0][1] * det_inv) % 26],
        [(-key[1][0] * det_inv) % 26, (key[0][0] * det_inv) % 26]
    ]

    plaintext = ""
    for i in range(0, len(ciphertext), 2):
        c1 = ord(ciphertext[i]) - 65
        c2 = ord(ciphertext[i+1]) - 65
        p1 = (inv_key[0][0] * c1 + inv_key[0][1] * c2) % 26
        p2 = (inv_key[1][0] * c1 + inv_key[1][1] * c2) % 26
        plaintext += chr(p1 + 65) + chr(p2 + 65)
    return plaintext

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('127.0.0.1', 5003))
server.listen(1)
print("Hill Cipher Server listening on port 5003...")

conn, addr = server.accept()
print(f"Connected to {addr}")

data = conn.recv(1024).decode()
ciphertext, k_str = data.split('|')
k_vals = list(map(int, k_str.split(',')))
key_matrix = [[k_vals[0], k_vals[1]], [k_vals[2], k_vals[3]]]

plaintext = decrypt_hill(ciphertext, key_matrix)
print(f"Received Ciphertext: {ciphertext}")
print(f"Decrypted Plaintext: {plaintext}")

conn.close()
server.close()
