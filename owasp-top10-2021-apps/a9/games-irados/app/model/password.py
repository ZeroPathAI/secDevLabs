import hashlib
import os

class Password:

    def __init__(self, password):
        self.password = password

    def get_hashed_password(self):
        salt = os.urandom(16)
        dk = hashlib.pbkdf2_hmac('sha256', self.password.encode(), salt, 100000)
        return salt.hex() + ':' + dk.hex()

    def validate_password(self, hashed_password):
        salt_hex, hash_hex = hashed_password.split(':')
        salt = bytes.fromhex(salt_hex)
        dk = hashlib.pbkdf2_hmac('sha256', self.password.encode(), salt, 100000)
        return hash_hex == dk.hex()

    def _make_hash(self, string):
        return hashlib.sha256(string).hexdigest()

    def _compare_password(self, password_1, password_2):
        return  password_1 == password_2
