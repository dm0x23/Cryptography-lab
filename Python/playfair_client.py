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

def prepare_text(text):
    text = "".join([c.upper() for c in text if c.isalpha()]).replace("J", "I")
    prepared = ""
    i = 0
    while i < len(text):
        a = text[i]
        b = text[i+1] if i + 1 < len(text) else 'X'
        if a == b:
            prepared += a + 'X'
            i += 1
        else:
            prepared += a + b
            i += 2
    return prepared

def find_position(matrix, char):
    for r in range(5):
        for c in range(5):
            if matrix[r][c] == char:
                return r, c

def encrypt_playfair(plaintext, key):
    matrix = create_matrix(key)
    prepared = prepare_text(plaintext)
    ciphertext = ""
    for i in range(0, len(prepared), 2):
        r1, c1 = find_position(matrix, prepared[i])
        r2, c2 = find_position(matrix, prepared[i+1])
        if r1 == r2:
            ciphertext += matrix[r1][(c1 + 1) % 5] + matrix[r2][(c2 + 1) % 5]
        elif c1 == c2:
            ciphertext += matrix[(r1 + 1) % 5][c1] + matrix[(r2 + 1) % 5][c2]
        else:
            ciphertext += matrix[r1][c2] + matrix[r2][c1]
    return ciphertext

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('127.0.0.1', 5002))

plaintext = input("Enter Plaintext: ")
key = input("Enter Keyword: ")

ciphertext = encrypt_playfair(plaintext, key)
print(f"Encrypted Ciphertext: {ciphertext}")

client.send(f"{ciphertext}|{key}".encode())
client.close()
