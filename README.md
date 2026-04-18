# 🔐 Password Manager (Python CLI)

## 📌 Overview

This project is a **secure password manager** built using Python. It allows users to store, retrieve, and manage credentials locally using **AES encryption** and a **master password system**.

All sensitive data is stored in an **encrypted JSON file**, ensuring confidentiality and protection against unauthorized access.

---

## 🚀 Features

* 🔑 Master password authentication
* 🔐 AES encryption (symmetric encryption)
* ➕ Add credentials
* 👀 Retrieve (view) stored credentials
* ❌ Delete credentials
* 🔍 Search credentials
* 🔒 Password masking (hidden display)
* 📁 Local encrypted JSON storage
* 🧠 SHA-256 hashing for key generation

---

## 🛠 Technologies Used

* **Python 3**
* **PyCryptodome** (AES encryption)
* **JSON** (data storage)
* **hashlib (SHA-256)** (secure key derivation)

---

## ⚙️ Installation

Install required dependency:

```
pip install pycryptodome
```

---

## ▶️ How to Run

```
python passkeep.py
```

---

## 🧠 How It Works

1. User enters a **master password**
2. Password is hashed using **SHA-256**
3. The hash is used as an **AES encryption key**
4. All credentials are:

   * Encrypted before saving
   * Decrypted only after correct password

---

## 🔐 Security Concepts Used

* **Encryption (AES)**
  Protects stored credentials

* **Hashing (SHA-256)**
  Converts password into secure key

* **Cipher**
  AES algorithm used for encryption/decryption

* **Cryptography**
  Overall method to secure data

---

## ⚠️ Limitations

* CLI-based (no GUI yet)
* No password recovery (by design)
* Basic key derivation (no salt / PBKDF2)

---

## 🔮 Future Scope

* GUI version (Tkinter)
* Password generator
* Clipboard copy feature
* Stronger key derivation (PBKDF2 + salt)
* Cloud sync (optional)

---

## ⚡ About Quantum Computing

Current encryption like AES-256 is considered **secure against classical attacks**.

However, **future quantum computers** may reduce security strength using algorithms like:

* **Grover’s Algorithm** (reduces brute-force complexity)

Still, AES-256 is expected to remain **relatively secure even in post-quantum era** with proper implementation.

---

## 📸 Screenshot

![Password Manager Output](screenshots/screenshot02.png)

---

## 👨‍💻 Author

Ayush Kumar

---

## 📜 License

This project is for educational purposes only.
