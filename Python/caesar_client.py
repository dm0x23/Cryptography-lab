import socket

def encrypt_caesar(text, shift):
    result = ""
    for char in text:
        if char.isupper():
            result += chr((ord(char) + shift - 65) % 26 + 65)
        elif char.islower():
            result += chr((ord(char) + shift - 97) % 26 + 97)
        else:
            result += char
    return result

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('127.0.0.1', 5001))

plaintext = input("Enter Plaintext: ")
shift = int(input("Enter Shift Key: "))

ciphertext = encrypt_caesar(plaintext, shift)
print(f"Encrypted Ciphertext: {ciphertext}")

client.send(f"{ciphertext}|{shift}".encode())
client.close()
