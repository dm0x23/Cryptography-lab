import socket

def decrypt_caesar(text, shift):
    result = ""
    for char in text:
        if char.isupper():
            result += chr((ord(char) - shift - 65) % 26 + 65)
        elif char.islower():
            result += chr((ord(char) - shift - 97) % 26 + 97)
        else:
            result += char
    return result

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('127.0.0.1', 5001))
server.listen(1)
print("Caesar Server listening on port 5001...")

conn, addr = server.accept()
print(f"Connected to {addr}")

data = conn.recv(1024).decode()
ciphertext, shift = data.rsplit('|', 1)
shift = int(shift)

plaintext = decrypt_caesar(ciphertext, shift)
print(f"Received Ciphertext: {ciphertext}")
print(f"Decrypted Plaintext: {plaintext}")

conn.close()
server.close()
