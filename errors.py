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

class PasswordMatchError(VaultError):
    """وقتی که رمز عبور اول با رمز عبور دوم یکسان نباشه"""
    pass

#اگر چیزی کم بود یا اشتباه بود بهم بگید اضافه کنم

#inquiline was here!