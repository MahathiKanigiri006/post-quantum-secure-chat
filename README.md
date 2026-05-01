
#Post-Quantum Secure Chat Web Application using Lattice-Based Encryption (LWE)

 📌 Project Overview

This project is a Full-Stack Secure Messaging Web Application built using Python Flask and Lattice-Based Cryptography (LWE - Learning With Errors).

The main objective is to demonstrate Post-Quantum Cryptography, where messages remain secure even against future quantum computer attacks.

This project combines Quantum Cryptography with Web Development to create a secure sender-receiver communication system.

---

 🚀 Features

- Secure Messaging System
- LWE-Based Encryption and Decryption
- Public and Private Key Generation
- Sender and Receiver Communication
- Attacker/Hacker View Simulation
- Receiver-only Secure Message Access
- Full Stack Web Application using Flask

---

## 🛠 Tech Stack

- Python
- Flask
- NumPy
- HTML
- CSS
- JavaScript
- Cryptography
- Post-Quantum Cryptography
- Lattice-Based Encryption (LWE)

---

## 🔐 Working Flow

1. Receiver generates Public Key and Private Key  
2. Sender uses Public Key to encrypt the message  
3. Encrypted message is sent securely  
4. Attacker can only see ciphertext  
5. Receiver uses Private Key to decrypt the original message  

---

## 📸 Project Screenshot

![Project Output](screenshot.png)

---

## 📷 Example Output

Original Message:
14-08-2005

Encrypted Message:
rkfjslwqz

Attacker Sees:
rkfjslwqz

Receiver Decrypts:
14-08-2005

---

## 👩‍💻 Developed By

Kanigiri Mahathi  
B.Tech CSE Student  
Minor in Quantum Technologies  
Interested in Quantum Cryptography and Full Stack Development

## ▶ How to Run

```bash
pip install flask numpy
python app.py
