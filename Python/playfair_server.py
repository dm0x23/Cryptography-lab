import socket

def create_matrix(key):
    key = key.upper().replace("J", "I")
    matrix = []
    seen = set()
    for char in key + "ABCDEFGHIKLMNOPQRSTUVWXYZ":
        if char.isalpha() and char not in seen:
            seen.add(char)
            matrix.append(char)
    return [matrix[i:i+5] for i in range(0, 25, 5)]

def find_position(matrix, char):
    for r in range(5):
        for c in range(5):
            if matrix[r][c] == char:
                return r, c

def decrypt_playfair(ciphertext, key):
    matrix = create_matrix(key)
    plaintext = ""
    for i in range(0, len(ciphertext), 2):
        r1, c1 = find_position(matrix, ciphertext[i])
        r2, c2 = find_position(matrix, ciphertext[i+1])
        if r1 == r2:
            plaintext += matrix[r1][(c1 - 1) % 5] + matrix[r2][(c2 - 1) % 5]
        elif c1 == c2:
            plaintext += matrix[(r1 - 1) % 5][c1] + matrix[(r2 - 1) % 5][c2]
        else:
            plaintext += matrix[r1][c2] + matrix[r2][c1]
    return plaintext

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('127.0.0.1', 5002))
server.listen(1)
print("Playfair Server listening on port 5002...")

conn, addr = server.accept()
print(f"Connected to {addr}")

data = conn.recv(1024).decode()
ciphertext, key = data.split('|')

plaintext = decrypt_playfair(ciphertext, key)
print(f"Received Ciphertext: {ciphertext}")
print(f"Decrypted Plaintext: {plaintext}")

conn.close()
server.close()
