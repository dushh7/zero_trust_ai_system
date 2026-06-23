# security/encryption.py

from cryptography.fernet import Fernet, InvalidToken
from security.key_manager import load_key


class EncryptionManager:

    def __init__(self):
        try:
            self.key = load_key()
            self.cipher = Fernet(self.key)
        except Exception as e:
            print(f"[ENCRYPTION ERROR] Failed to initialize cipher: {e}")
            self.key = None
            self.cipher = None

    # =========================
    # ENCRYPTION (SAFE)
    # =========================
    def encrypt(self, message: str) -> str:

        if not message:
            return ""

        if self.cipher is None:
            return "[ENCRYPTION FAILED]"

        try:
            encrypted = self.cipher.encrypt(message.encode())
            return encrypted.decode()

        except Exception as e:
            return f"[ENCRYPTION ERROR] {str(e)}"

    # =========================
    # DECRYPTION (SAFE)
    # =========================
    def decrypt(self, encrypted_message: str) -> str:

        if not encrypted_message:
            return ""

        if self.cipher is None:
            return "[DECRYPTION FAILED]"

        try:
            decrypted = self.cipher.decrypt(encrypted_message.encode())
            return decrypted.decode()

        except InvalidToken:
            return "[INVALID ENCRYPTION KEY OR CORRUPTED DATA]"

        except Exception as e:
            return f"[DECRYPTION ERROR] {str(e)}"