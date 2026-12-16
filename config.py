import string


# اسم مسیرهای ذخیره‌سازی
DATA_DIR = "data"
VAULT_FILE = "data/vault.json"
MASTER_FILE = "data/master.json"
LOG_FILE = "data/log.txt"


# محدودیت‌های رمز عبور
MIN_MASTER_LENGTH = 8
MAX_LOGIN_TRIES = 3

MIN_PASSWORD_LENGTH = 6
MAX_PASSWORD_LENGTH = 64


#  دسته‌بندی حرفا
LOWER = string.ascii_lowercase
UPPER = string.ascii_uppercase
DIGITS = string.digits

SYMBOLS = "!@#$%^&*()-_=+?"


# قدرت رمز عبور
WEAK = "weak"
MEDIUM = "medium"
STRONG = "strong"


#inquiline was here!