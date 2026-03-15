import random
import string

class PasswordGenerator:

    def __init__(self, length=12):
        self.length = length

    def generate_password(self):
        letters = string.ascii_letters
        numbers = string.digits
        symbols = string.punctuation

        all_characters = letters + numbers + symbols

        password = ''.join(random.choice(all_characters) for _ in range(self.length))

        return password