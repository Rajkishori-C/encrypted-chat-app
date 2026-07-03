# Encrypted Chat Application

A command-line encrypted chat system built in Python from scratch.
All messages are encrypted using AES-128 (CBC mode) before transmission.
Built to understand TCP socket programming, cryptography, and network security.

## How It Works
1. Server starts and listens for incoming TCP connections on port 5000
2. Client connects to the server via 127.0.0.1:5000
3. User types a message -> AES encryption -> bytes sent over TCP
4. Server receives bytes -> AES decryption -> displays original message
5. Server replies -> same encryption process in reverse

## Architecture
```
[Client Terminal]          [Server Terminal]
    client.py         <-->      server.py
  encrypt(msg)                decrypt(data)
  send(bytes)                 recv(bytes)
       |                           |
       +------- 127.0.0.1:5000 ----+
              (AES encrypted traffic)
```

## Setup
```bash
git clone https://github.com/yourusername/encrypted-chat-app
cd encrypted-chat-app
pip3 install cryptography
```

## Usage
```bash
# Terminal 1 - Start the server
python3 server.py

# Terminal 2 - Start the client
python3 client.py
```
Type messages in the client. Reply in the server. Type `exit` to quit.

## Skills Demonstrated
- Python socket programming (TCP client-server architecture)
- AES-128 encryption and decryption (CBC mode with PKCS7 padding)
- IV generation and management for cryptographic security
- Network error handling (disconnections, invalid data, port conflicts)
- Wireshark traffic analysis to verify encryption

## Disclaimer
This project is built for educational purposes to understand networking
and cryptography concepts. All communication is on localhost only.
