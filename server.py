import socket
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.backends import default_backend
import os

# MUST be identical to client.py — 16 bytes = AES-128 key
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


def start_server():
    print('=' * 50)
    print('   ENCRYPTED CHAT SERVER')
    print('   AES-128 CBC | Python Sockets')
    print('=' * 50)
    HOST = '127.0.0.1'
    PORT = 5000
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    try:
        server.bind((HOST, PORT))
        server.listen(1)
        print(f'[*] Listening on {HOST}:{PORT}')
        print('[*] Waiting for connection...')
        conn, addr = server.accept()
        print(f'[+] Secure connection from {addr[0]}:{addr[1]}')
        print('[*] Type your reply after each client message.')
        print('[*] Type exit to end the chat.')
        print('-' * 50)
        while True:
            try:
                encrypted_data = conn.recv(4096)
                if not encrypted_data:
                    print('[-] Client disconnected.')
                    break
                message = decrypt_message(encrypted_data, KEY)
                print(f'[CLIENT]: {message}')
                if message.lower() == 'exit':
                    print('[-] Client ended the chat.')
                    break
                reply = input('[YOU]: ')
                if not reply:
                    reply = '(no message)'
                encrypted_reply = encrypt_message(reply, KEY)
                conn.send(encrypted_reply)
                if reply.lower() == 'exit':
                    print('[-] You ended the chat.')
                    break
            except ConnectionResetError:
                print('[-] Connection lost unexpectedly.')
                break
            except ValueError as e:
                print(f'[-] Decryption error: {e}')
                print('[-] Keys may not match between server and client.')
                break
    except OSError as e:
        print(f'[!] Could not start server: {e}')
        print('[!] Is another server already running on port 5000?')
    except KeyboardInterrupt:
        print('\n[-] Server stopped by user (Ctrl+C).')
    finally:
        try:
            conn.close()
        except:
            pass
        server.close()
        print('[*] Server shut down cleanly.')


if __name__ == '__main__':
    start_server()
