import socket
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.backends import default_backend
import os

# MUST be identical to server.py — 16 bytes = AES-128 key
KEY = b'MySecretKey12345'


def encrypt_message(message, key):
    message_bytes = message.encode('utf-8')
    padder = padding.PKCS7(128).padder()
    padded = padder.update(message_bytes) + padder.finalize()
    iv = os.urandom(16)
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    encryptor = cipher.encryptor()
    ciphertext = encryptor.update(padded) + encryptor.finalize()
    return iv + ciphertext


def decrypt_message(encrypted_data, key):
    iv = encrypted_data[:16]
    ciphertext = encrypted_data[16:]
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    decryptor = cipher.decryptor()
    padded_message = decryptor.update(ciphertext) + decryptor.finalize()
    unpadder = padding.PKCS7(128).unpadder()
    message_bytes = unpadder.update(padded_message) + unpadder.finalize()
    return message_bytes.decode('utf-8')


def start_client():
    print('=' * 50)
    print('   ENCRYPTED CHAT CLIENT')
    print('   AES-128 CBC | Python Sockets')
    print('=' * 50)
    HOST = '127.0.0.1'
    PORT = 5000
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        print(f'[*] Connecting to {HOST}:{PORT}...')
        client.connect((HOST, PORT))
        print('[+] Secure encrypted connection established!')
        print('[*] Type your message and press Enter to send.')
        print('[*] Type exit to quit.')
        print('-' * 50)
        while True:
            try:
                message = input('[YOU]: ')
                if not message:
                    continue
                encrypted = encrypt_message(message, KEY)
                client.send(encrypted)
                if message.lower() == 'exit':
                    print('[-] You ended the chat.')
                    break
                encrypted_reply = client.recv(4096)
                if not encrypted_reply:
                    print('[-] Server disconnected.')
                    break
                reply = decrypt_message(encrypted_reply, KEY)
                print(f'[SERVER]: {reply}')
                if reply.lower() == 'exit':
                    print('[-] Server ended the chat.')
                    break
            except ConnectionResetError:
                print('[-] Connection to server lost.')
                break
            except ValueError as e:
                print(f'[-] Decryption error: {e}')
                break
    except ConnectionRefusedError:
        print(f'[!] Could not connect to {HOST}:{PORT}')
        print('[!] Make sure the server is running first!')
    except KeyboardInterrupt:
        print('\n[-] Client stopped by user (Ctrl+C).')
    finally:
        client.close()
        print('[*] Connection closed.')


if __name__ == '__main__':
    start_client()
