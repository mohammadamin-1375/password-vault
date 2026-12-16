#این فایل برای خطاها است

class VaultError(Exception):
    """کلاس پایه برای تمام خطاها"""
    pass

class InvalidLengthError(VaultError):
    """وقتی که طول رمز عبور بیش از حد باشد"""
    pass

class DuplicateSiteError(VaultError):
    """وقتی که سایت تکراری باشد"""
    pass

class SiteNotFoundError(VaultError):
    """وقتی که سایت پیدا نشود"""
    pass

class PasswordMismatchError(VaultError):
    """وقتی که رمز عبور اول با رمز عبور دوم یکسان نباشه"""
    pass

class AuthLockedError(VaultError):
    """وقتی تعداد تلاش های ورود تموم شده باشه"""
    pass

class CorruptFileError(VaultError):
    """وقتی فایل ذخیره سازی خراب شده باشه یا غیر قابل خوندن باشه"""
    pass
#اگر چیزی کم بود یا اشتباه بود بهم بگید اضافه کنم

#inquiline was here!