from config import MAX_LOGIN_TRIES,MIN_MASTER_LENGTH
from errors import InvalidLengthError,PasswordMismatchError

class MasterAuth:
    """کلاس مدیریت رمز اصلی و وضعیت ورود"""

    def __init__(self,saved_master: str | None) -> None:
        """
        رمز اصلی را نگه می‌دارد
        اگر برنامه برای اولین بار اجرا شود، هنوز رمزی وجود ندارد و ورودی None است
        """
        self._master = saved_master
        self.tries_left = MAX_LOGIN_TRIES

    def is_first_run(self) -> bool:
        """
        اگر هنوز رمز اصلی تعریف نشده باشد، True برمی‌گرداند
        """
        return self._master is None