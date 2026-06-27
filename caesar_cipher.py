"""
=============================================================================
Caesar Cipher Encryption & Decryption Tool
=============================================================================
Author      : Cyber Security Intern
Project     : Task 01 - Classical Cryptography Implementation
Description : A menu-driven terminal application that implements the Caesar
              Cipher algorithm to encrypt and decrypt text using a user-defined
              shift value.
=============================================================================
"""

import os
import sys
import time


# ─────────────────────────────────────────────────────────────────────────────
# DISPLAY UTILITIES
# ─────────────────────────────────────────────────────────────────────────────

def clear_screen():
    """Clear the terminal screen for a clean UI experience."""
    os.system('cls' if os.name == 'nt' else 'clear')


def print_banner():
    """Display the application banner / title header."""
    banner = """
╔══════════════════════════════════════════════════════════════════╗
║         CAESAR CIPHER ENCRYPTION & DECRYPTION TOOL              ║
║                  Cyber Security Internship — Task 01             ║
╚══════════════════════════════════════════════════════════════════╝
    """
    print(banner)


def print_divider(char="─", width=68):
    """Print a horizontal divider line."""
    print(char * width)


def print_section(title):
    """Print a styled section heading."""
    print()
    print_divider()
    print(f"  {title}")
    print_divider()


def print_success(message):
    """Print a success message with a visual indicator."""
    print(f"\n  ✔  {message}")


def print_error(message):
    """Print an error message with a visual indicator."""
    print(f"\n  ✘  ERROR: {message}")


def print_info(message):
    """Print an informational message with a visual indicator."""
    print(f"\n  ℹ  {message}")


# ─────────────────────────────────────────────────────────────────────────────
# INPUT VALIDATION
# ─────────────────────────────────────────────────────────────────────────────

def get_shift_value():
    """
    Prompt the user for a shift value and validate the input.

    Returns:
        int: A validated shift value in the range 1–25.

    Raises:
        SystemExit: If the user aborts with Ctrl+C.
    """
    while True:
        try:
            raw = input("\n  Enter shift value (1–25): ").strip()

            # Guard: empty input
            if not raw:
                print_error("Shift value cannot be empty. Please enter a number between 1 and 25.")
                continue

            shift = int(raw)

            # Guard: out-of-range
            if not (1 <= shift <= 25):
                print_error(f"'{shift}' is out of range. Please enter a value between 1 and 25.")
                continue

            return shift

        except ValueError:
            print_error(f"'{raw}' is not a valid integer. Please enter a whole number.")
        except KeyboardInterrupt:
            print("\n\n  Operation cancelled by user.")
            raise SystemExit(0)


def get_text_input(prompt="  Enter text: "):
    """
    Prompt the user for a non-empty text string.

    Args:
        prompt (str): The input prompt to display.

    Returns:
        str: The validated, non-empty text string.

    Raises:
        SystemExit: If the user aborts with Ctrl+C.
    """
    while True:
        try:
            text = input(prompt).strip()

            if not text:
                print_error("Text cannot be empty. Please enter at least one character.")
                continue

            return text

        except KeyboardInterrupt:
            print("\n\n  Operation cancelled by user.")
            raise SystemExit(0)


def get_menu_choice(valid_choices):
    """
    Prompt the user for a menu selection and validate it.

    Args:
        valid_choices (list): List of accepted string choices.

    Returns:
        str: The validated user choice.

    Raises:
        SystemExit: If the user aborts with Ctrl+C.
    """
    while True:
        try:
            choice = input("\n  Enter your choice: ").strip()

            if choice not in valid_choices:
                print_error(f"Invalid option '{choice}'. Please choose from: {', '.join(valid_choices)}")
                continue

            return choice

        except KeyboardInterrupt:
            print("\n\n  Exiting... Goodbye!")
            raise SystemExit(0)


# ─────────────────────────────────────────────────────────────────────────────
# CAESAR CIPHER CORE LOGIC
# ─────────────────────────────────────────────────────────────────────────────

def caesar_encrypt(plaintext, shift):
    """
    Encrypt plaintext using the Caesar Cipher algorithm.

    The cipher shifts each letter forward in the alphabet by `shift` positions.
    Non-alphabetic characters (digits, spaces, punctuation) are preserved as-is.
    Both uppercase and lowercase letters are handled independently.

    Algorithm:
        Encrypted char = chr(((ord(char) - base) + shift) % 26 + base)
        where base = ord('A') for uppercase, ord('a') for lowercase.

    Args:
        plaintext (str): The original text to encrypt.
        shift     (int): The number of positions to shift each letter.

    Returns:
        str: The encrypted ciphertext.

    Example:
        >>> caesar_encrypt("Hello, World!", 3)
        'Khoor, Zruog!'
    """
    ciphertext = []

    for char in plaintext:
        if char.isalpha():
            # Determine the ASCII base for the character's case
            base = ord('A') if char.isupper() else ord('a')
            # Apply the Caesar shift with wrap-around using modulo 26
            shifted = (ord(char) - base + shift) % 26 + base
            ciphertext.append(chr(shifted))
        else:
            # Preserve non-alphabetic characters unchanged
            ciphertext.append(char)

    return ''.join(ciphertext)


def caesar_decrypt(ciphertext, shift):
    """
    Decrypt ciphertext that was encrypted with the Caesar Cipher.

    Decryption is achieved by applying the inverse shift — shifting each
    letter backward by `shift` positions in the alphabet.

    Args:
        ciphertext (str): The encrypted text to decrypt.
        shift      (int): The shift value used during encryption.

    Returns:
        str: The recovered plaintext.

    Example:
        >>> caesar_decrypt("Khoor, Zruog!", 3)
        'Hello, World!'
    """
    # Decryption is equivalent to encrypting with the complementary shift
    return caesar_encrypt(ciphertext, 26 - shift)


def brute_force_decrypt(ciphertext):
    """
    Attempt all 25 possible Caesar Cipher shifts on the ciphertext.

    Useful when the shift value is unknown. Outputs all 25 possible
    decryptions so the user can identify the meaningful plaintext.

    Args:
        ciphertext (str): The encrypted text to analyse.

    Returns:
        list[tuple]: A list of (shift, decrypted_text) pairs for shifts 1–25.
    """
    results = []
    for shift in range(1, 26):
        decrypted = caesar_decrypt(ciphertext, shift)
        results.append((shift, decrypted))
    return results


# ─────────────────────────────────────────────────────────────────────────────
# MENU HANDLERS
# ─────────────────────────────────────────────────────────────────────────────

def handle_encrypt():
    """
    Handle the Encrypt option from the main menu.

    Guides the user through entering plaintext and a shift value,
    then displays the resulting ciphertext with a summary.
    """
    print_section("ENCRYPT TEXT")

    print("\n  Enter the text you want to encrypt.")
    print("  (Letters will be shifted; spaces, numbers & symbols are preserved)\n")

    plaintext = get_text_input("  Plaintext  : ")
    shift      = get_shift_value()

    # Perform encryption
    ciphertext = caesar_encrypt(plaintext, shift)

    # Display results
    print()
    print_divider("─")
    print(f"  Plaintext  : {plaintext}")
    print(f"  Shift      : {shift}")
    print(f"  Ciphertext : {ciphertext}")
    print_divider("─")
    print_success("Encryption successful!")

    # Show character mapping for educational value
    print_info("Sample character mapping (first 5 letters of alphabet with this shift):")
    samples = "ABCDE"
    mapped  = caesar_encrypt(samples, shift)
    mapping = "  " + "  →  ".join([f"{a} → {b}" for a, b in zip(samples, mapped)])
    print(f"\n{mapping}\n")


def handle_decrypt():
    """
    Handle the Decrypt option from the main menu.

    Guides the user through entering ciphertext and a shift value,
    then displays the recovered plaintext.
    """
    print_section("DECRYPT TEXT")

    print("\n  Enter the ciphertext you want to decrypt.")
    print("  (You must know the original shift value used for encryption)\n")

    ciphertext = get_text_input("  Ciphertext : ")
    shift       = get_shift_value()

    # Perform decryption
    plaintext = caesar_decrypt(ciphertext, shift)

    # Display results
    print()
    print_divider("─")
    print(f"  Ciphertext : {ciphertext}")
    print(f"  Shift      : {shift}")
    print(f"  Plaintext  : {plaintext}")
    print_divider("─")
    print_success("Decryption successful!")


def handle_brute_force():
    """
    Handle the Brute-Force Analysis option from the main menu.

    Decrypts the ciphertext with all 25 possible shift values
    and presents a numbered table for the user to inspect.
    """
    print_section("BRUTE-FORCE ANALYSIS  (All 25 Shifts)")

    print("\n  Enter the ciphertext to analyse. All 25 possible decryptions")
    print("  will be shown so you can identify the correct plaintext.\n")

    ciphertext = get_text_input("  Ciphertext : ")
    results    = brute_force_decrypt(ciphertext)

    print()
    print_divider()
    print(f"  {'Shift':<8}  {'Decrypted Text'}")
    print_divider()

    for shift, text in results:
        print(f"  {shift:<8}  {text}")

    print_divider()
    print_info("Identify the shift that produces meaningful text — that is your plaintext.")


def handle_about():
    """Display project information and algorithm explanation."""
    print_section("ABOUT THIS TOOL")

    about_text = """
  PROJECT       : Caesar Cipher Encryption & Decryption Tool
  TASK          : Cyber Security Internship — Task 01
  LANGUAGE      : Python 3

  ──────────────────────────────────────────────────────────────────

  WHAT IS THE CAESAR CIPHER?

  The Caesar Cipher is one of the oldest and simplest known encryption
  techniques. It is a substitution cipher in which each letter in the
  plaintext is shifted a fixed number of positions down (or up) the
  alphabet. The method is named after Julius Caesar, who used it in his
  private correspondence.

  ALGORITHM:
    Encrypt : E(x) = (x + n) mod 26
    Decrypt : D(x) = (x − n) mod 26
    Where   : x = letter position (A=0 … Z=25), n = shift value

  EXAMPLE (shift = 3):
    Plaintext  → A  B  C  D  E … X  Y  Z
    Ciphertext → D  E  F  G  H … A  B  C

    "Hello World" → "Khoor Zruog"

  FEATURES OF THIS TOOL:
    ✔  Encrypt any text with a custom shift value (1–25)
    ✔  Decrypt ciphertext when the shift is known
    ✔  Brute-force all 25 shifts to crack unknown ciphertexts
    ✔  Preserves spaces, digits, and special characters
    ✔  Full input validation and error handling
    ✔  Clean, professional terminal interface

  NOTE ON SECURITY:
    The Caesar Cipher is NOT secure for modern use. It has only 25
    possible keys and is trivially broken by frequency analysis or
    brute-force. It is studied as the foundation of classical
    cryptography and an educational introduction to cipher concepts.
    """
    print(about_text)


# ─────────────────────────────────────────────────────────────────────────────
# MAIN MENU
# ─────────────────────────────────────────────────────────────────────────────

def display_main_menu():
    """Render the main menu options in the terminal."""
    print_banner()
    print("  Select an operation:\n")
    print("    [1]  Encrypt Text")
    print("    [2]  Decrypt Text")
    print("    [3]  Brute-Force Analysis (try all shifts)")
    print("    [4]  About / Algorithm Info")
    print("    [5]  Exit")
    print()
    print_divider()


def main():
    """
    Entry point — main application loop.

    Continuously displays the menu and dispatches to the appropriate
    handler until the user chooses to exit.
    """
    # Map menu choices to handler functions
    menu_actions = {
        '1': handle_encrypt,
        '2': handle_decrypt,
        '3': handle_brute_force,
        '4': handle_about,
    }

    while True:
        clear_screen()
        display_main_menu()

        choice = get_menu_choice(['1', '2', '3', '4', '5'])

        if choice == '5':
            clear_screen()
            print_banner()
            print("  Thank you for using the Caesar Cipher Tool.")
            print("  — Cyber Security Internship, Task 01 Complete —\n")
            print_divider()
            print()
            sys.exit(0)

        # Execute the selected handler
        menu_actions[choice]()

        # Pause before returning to the menu
        input("\n  Press Enter to return to the main menu...")


# ─────────────────────────────────────────────────────────────────────────────
# ENTRY POINT
# ─────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    main()
