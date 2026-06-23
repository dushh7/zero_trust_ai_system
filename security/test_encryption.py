# security/test_encryption.py

from security.encryption import EncryptionManager

enc = EncryptionManager()

message = "My bank password is 1234"

encrypted = enc.encrypt(message)
decrypted = enc.decrypt(encrypted)

print("Original:", message)
print("Encrypted:", encrypted)
print("Decrypted:", decrypted)