import socket

def encrypt_hill(plaintext, key):
    text = "".join([c.upper() for c in plaintext if c.isalpha()])
    if len(text) % 2 != 0:
        text += 'X'

    ciphertext = ""
    for i in range(0, len(text), 2):
        p1 = ord(text[i]) - 65
        p2 = ord(text[i+1]) - 65
        c1 = (key[0][0] * p1 + key[0][1] * p2) % 26
        c2 = (key[1][0] * p1 + key[1][1] * p2) % 26
        ciphertext += chr(c1 + 65) + chr(c2 + 65)
    return ciphertext

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('127.0.0.1', 5003))

plaintext = input("Enter Plaintext: ")
print("Enter 4 integers for 2x2 invertible key matrix:")
k = list(map(int, input().split()))
key_matrix = [[k[0], k[1]], [k[2], k[3]]]

ciphertext = encrypt_hill(plaintext, key_matrix)
print(f"Encrypted Ciphertext: {ciphertext}")

k_str = ",".join(map(str, k))
client.send(f"{ciphertext}|{k_str}".encode())
client.close()
