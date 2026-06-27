# 🔐 Caesar Cipher Encryption & Decryption Tool

> **Cyber Security Internship — Task 01 | Classical Cryptography Implementation**

A professional, menu-driven terminal application that implements the **Caesar Cipher** algorithm in Python. Built as part of a Cyber Security Internship to demonstrate understanding of classical encryption techniques, input validation, error handling, and clean code architecture.

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Project Structure](#project-structure)
- [Technologies Used](#technologies-used)
- [Installation](#installation)
- [Usage](#usage)
- [Example Inputs & Outputs](#example-inputs--outputs)
- [Running Tests](#running-tests)
- [Algorithm Explained](#algorithm-explained)
- [Learning Outcomes](#learning-outcomes)
- [License](#license)

---

## Overview

The **Caesar Cipher** is one of the earliest and most well-known encryption techniques. Named after Julius Caesar, who reportedly used it in his private correspondence, it works by shifting each letter in the plaintext a fixed number of positions down (or up) the alphabet.

This tool implements the cipher in a clean, interactive terminal interface with full validation, error handling, and an educational brute-force analysis mode.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🔒 **Encrypt Text** | Encrypt any string with a custom shift value (1–25) |
| 🔓 **Decrypt Text** | Decrypt ciphertext when the shift value is known |
| 🧠 **Brute-Force Analysis** | Try all 25 possible shifts to crack an unknown ciphertext |
| 🔡 **Case Preservation** | Uppercase and lowercase letters are handled independently |
| 🛡️ **Input Validation** | Robust validation for shift values and text input |
| ⚠️ **Error Handling** | Graceful handling of invalid input and keyboard interrupts |
| 🔣 **Non-Alpha Preservation** | Spaces, digits, and special characters are kept unchanged |
| 📚 **About / Info Screen** | Built-in explanation of the Caesar Cipher algorithm |
| ✅ **Unit Tests** | Full test suite covering encryption, decryption, and edge cases |
| 💻 **Clean UI** | Styled terminal interface with dividers, icons, and clear prompts |

---

## 📁 Project Structure

```
caesar_cipher_tool/
│
├── caesar_cipher.py          # Main application (entry point)
├── test_caesar_cipher.py     # Unit tests
├── README.md                 # Project documentation
└── requirements.txt          # Dependencies (none — stdlib only)
```

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| **Python 3.x** | Core programming language |
| **os module** | Cross-platform screen clearing |
| **sys module** | Clean application exit |
| **unittest** | Built-in Python testing framework |

> ✅ **No external libraries required.** This project uses Python's standard library only.

---

## ⚙️ Installation

### Prerequisites

- Python 3.6 or higher
- A terminal / command prompt

### Steps

```bash
# 1. Clone the repository
git clone https://github.com/your-username/caesar-cipher-tool.git

# 2. Navigate into the project directory
cd caesar-cipher-tool

# 3. Run the application (no installation required)
python caesar_cipher.py
```

---

## 🚀 Usage

Launch the application:

```bash
python caesar_cipher.py
```

You will see the main menu:

```
╔══════════════════════════════════════════════════════════════════╗
║         CAESAR CIPHER ENCRYPTION & DECRYPTION TOOL              ║
║                  Cyber Security Internship — Task 01             ║
╚══════════════════════════════════════════════════════════════════╝

  Select an operation:

    [1]  Encrypt Text
    [2]  Decrypt Text
    [3]  Brute-Force Analysis (try all shifts)
    [4]  About / Algorithm Info
    [5]  Exit
```

### Menu Options

| Option | Description |
|---|---|
| `1` | Enter plaintext + shift → get ciphertext |
| `2` | Enter ciphertext + shift → get plaintext |
| `3` | Enter ciphertext → see all 25 possible decryptions |
| `4` | Learn about the Caesar Cipher algorithm |
| `5` | Exit the application |

---

## 📊 Example Inputs & Outputs

### 🔒 Encryption

```
  Plaintext  : Hello, World!
  Shift      : 3
  Ciphertext : Khoor, Zruog!
```

```
  Plaintext  : Cyber Security 2026
  Shift      : 13
  Ciphertext : Plore Frphevgl 2026
```

```
  Plaintext  : The Quick Brown Fox!
  Shift      : 7
  Ciphertext : Aol Xbpjr Iyvdu Mve!
```

### 🔓 Decryption

```
  Ciphertext : Khoor, Zruog!
  Shift      : 3
  Plaintext  : Hello, World!
```

```
  Ciphertext : Plore Frphevgl 2026
  Shift      : 13
  Plaintext  : Cyber Security 2026
```

### 🧠 Brute-Force Analysis

```
  Ciphertext : Khoor

  Shift     Decrypted Text
  ────────────────────────────────
  1         Jgnnq
  2         Ifmmp
  3         Hello        ← correct plaintext identified at shift 3
  4         Gdkkn
  ...
```

---

## ✅ Running Tests

```bash
# Run the full test suite with verbose output
python -m pytest test_caesar_cipher.py -v

# Or using Python's built-in unittest runner
python test_caesar_cipher.py
```

### Test Coverage

| Test Class | Tests |
|---|---|
| `TestCaesarEncrypt` | Basic shifts, wrap-around, mixed case, special chars |
| `TestCaesarDecrypt` | Round-trip for all 25 shifts, classic examples |
| `TestBruteForce` | Result count, shift range, correctness, tuple format |

---

## 🔬 Algorithm Explained

### Encryption Formula

```
E(x) = (x + n) mod 26
```

### Decryption Formula

```
D(x) = (x - n + 26) mod 26
```

Where:
- `x` = the position of the letter in the alphabet (A=0, B=1, … Z=25)
- `n` = the shift value

### Visual Example (Shift = 3)

```
Plain:   A B C D E F G H I J K L M N O P Q R S T U V W X Y Z
Cipher:  D E F G H I J K L M N O P Q R S T U V W X Y Z A B C
```

### Why Modulo 26?

The `% 26` operation ensures that the shift wraps around the alphabet. For example, shifting `Z` (position 25) by 3 gives position 28, and `28 % 26 = 2`, which maps back to `C`.

---

## 📚 Learning Outcomes

This project demonstrates proficiency in the following areas relevant to Cyber Security and Python development:

### Cryptography Concepts
- ✅ Understanding of classical substitution ciphers
- ✅ Encryption and decryption using modular arithmetic
- ✅ Brute-force attack methodology on weak ciphers
- ✅ Understanding of key-space and cipher security limitations
- ✅ Frequency analysis as a cryptanalysis technique

### Python Programming Skills
- ✅ Modular function design and single-responsibility principle
- ✅ Input validation and defensive programming
- ✅ Exception handling with `try/except` and `KeyboardInterrupt`
- ✅ String manipulation and character-level operations using `ord()` / `chr()`
- ✅ Unit testing with Python's `unittest` framework
- ✅ Clean code with professional docstrings and inline comments
- ✅ Cross-platform terminal UI design

### Software Engineering Practices
- ✅ Structured project layout
- ✅ Comprehensive README documentation
- ✅ Version control readiness (Git/GitHub)
- ✅ Separation of concerns (UI, logic, validation, testing)

---

## 📄 License

This project is created for educational purposes as part of a **Cyber Security Internship**.

---

## 👤 Author

**Cyber Security Intern**
Task 01 — Classical Cryptography Implementation

---

> *"Cryptography is the practice and study of techniques for secure communication in the presence of adversarial behavior."*
