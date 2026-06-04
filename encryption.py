# encryption.py

from cryptography.fernet import Fernet
import os
from config import KEY_FILE


def generate_key():
    """
    Generate encryption key.
    """

    key = Fernet.generate_key()

    with open(KEY_FILE, "wb") as key_file:
        key_file.write(key)

    print("[+] New encryption key generated")


def load_key():
    """
    Load encryption key.
    """

    if not os.path.exists(KEY_FILE):
        generate_key()

    with open(KEY_FILE, "rb") as key_file:
        return key_file.read()


def get_cipher():
    """
    Return Fernet cipher object.
    """

    key = load_key()
    return Fernet(key)


def encrypt_message(message):
    """
    Encrypt text.
    """

    cipher = get_cipher()

    encrypted = cipher.encrypt(
        message.encode()
    )

    return encrypted


def decrypt_message(encrypted_message):
    """
    Decrypt text.
    """

    cipher = get_cipher()

    decrypted = cipher.decrypt(
        encrypted_message
    )

    return decrypted.decode()