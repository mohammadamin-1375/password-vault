import random
from config import LOWER, UPPER, DIGITS, SYMBOLS, WEAK, MEDIUM, STRONG
from config import MIN_PASSWORD_LENGTH, MAX_PASSWORD_LENGTH
from errors import InvalidLengthError

class PasswordGenerator:
    """کلاس ساختن رمز تصادفی"""

    def __init__(self, length: int, use_upper: bool = True, use_digits: bool = True, use_symbols: bool = True) -> None:
        """تنظیمات رمز رو نگه می داره"""
       
        if length < MIN_PASSWORD_LENGTH:
            raise InvalidLengthError("password is shorter than valid one")
        if length > MAX_PASSWORD_LENGTH:
            raise InvalidLengthError("password is  than valid one")
        