import math
import random
from config import LOWER, UPPER, DIGITS, SYMBOLS, WEAK, MEDIUM, STRONG
from config import MIN_PASSWORD_LENGTH, MAX_PASSWORD_LENGTH
from errors import InvalidLengthError

class PasswordGenerator:
    """چک کردن رمز"""

    def __init__(self, length: int, use_upper: bool = True, use_digits: bool = True, use_symbols: bool = True) -> None:
        """تنظیمات رمز رو نگه می داره"""
       
        if length < MIN_PASSWORD_LENGTH:
            raise InvalidLengthError("password is shorter than valid one")
        if length > MAX_PASSWORD_LENGTH:
            raise InvalidLengthError("password is longer than valid one")
        self.length = length
        self.use_upper = use_upper
        self.use_digits = use_digits
        self.use_symbols = use_symbols
    def active_groups(self) -> list[str]:
        """لیست دسته های کاراکتری که روشن هستند"""
        groups = [LOWER]
        if self.use_upper == True:
            groups.append(UPPER)
        if self.use_digits == True:
            groups.append(DIGITS)
        if self.use_symbols == True:
            groups.append(SYMBOLS)
        return groups   
    def alphabet(self) -> str:
        """همه کاراکترهای مجاز پشت هم"""
        return "".join(self.active_groups())
    def generate(self) -> str:
        """ساختن رمز تصادفی"""
        chars = []
        for g in self.active_groups():
            c = random.choice(g)
            chars.append(c)
        alphabet = self.alphabet()
        while len(chars) < self.length:
            chars.append(random.choice(alphabet))
        random.shuffle(chars)
        result = ""
        for c in chars:
            result = result + c
        return result
    def combinations(self) -> float:
        """تعداد کل رمزهایی که با این تنظیمات ممکن است ساخته بشه"""
        return math.pow(len(self.alphabet()), self.length)
    
def used_categories(password: str) -> set[str]:
      """دسته های استفاده شده توی رمز رو برمی گردونه"""
      cats = set()
      for ch in password:
         if ch in LOWER:
            cats.add("lower")
         elif ch in UPPER:
            cats.add("upper")
         elif ch in DIGITS:
             cats.add("digit")
         else:
            cats.add("symbol")
      return cats  
def check_strength(password: str) -> str:
      """قدرت رمز رو برمی گردونه"""
      num = len(used_categories(password))
      if len(password) < 8:
        return WEAK
      if num == 1:
        return WEAK
      if len(password) >= 12:
        if num >= 3:
            return STRONG
      return MEDIUM
def strength_counts(passwords: list[str]) -> dict[str, int]:
    """می‌شماره چند رمز ضعیف، متوسط و قوی است"""
    counts = {WEAK: 0, MEDIUM: 0, STRONG: 0}
    for p in passwords:
        counts[check_strength(p)] += 1
    return counts
def strength_label(level: str) -> str:
    """نام فارسی سطح قدرت رمز را برمی‌گرداند"""
    names = {WEAK: "ضعیف", MEDIUM: "متوسط", STRONG: "قوی"}
    return names.get(level, "نامشخص")   
# اینجا تست می کنیم
if __name__ == "__main__":
    print("--- check_strength test: ---")
    print(check_strength("abc"))
    print(check_strength("abcd1234"))
    print(check_strength("Abcdefgh12!x"))
    print("--- strength_label test ---")

    print(strength_label("weak"))

    print(strength_label("medium"))

    print(strength_label("strong"))

    print(strength_label("???"))

    print("--- generator test ---")
    g = PasswordGenerator(10)
    print(g.generate())
    print(g.active_groups())

    print("---used_categories test ---")
    print(used_categories("abC1"))
