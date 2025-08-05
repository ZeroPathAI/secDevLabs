import hashlib
import os


class Password:

    def __init__(self, password):
        self.password = password

    def get_hashed_password(self):
        return self._make_hash(self.password)

    def validate_password(self, hashed_password):
        try:
            salt, _ = hashed_password.split('$', 1)
        except ValueError:
            return False
        # Recreate hash with extracted salt and compare full stored string
        return hashed_password == self._make_hash(self.password, salt)

    def _make_hash(self, string, salt=None):
        # Use PBKDF2-HMAC with a random salt and key stretching
        if salt is None:
            salt = os.urandom(16)
        else:
            salt = bytes.fromhex(salt)
        dk = hashlib.pbkdf2_hmac('sha256', string.encode('utf-8'), salt, 100000)
        # Store salt and derived key in hex separated by $
        return salt.hex() + '$' + dk.hex()

    def _compare_password(self, password_1, password_2):
        return password_1 == password_2
