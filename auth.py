from config import MAX_LOGIN_TRIES,MIN_MASTER_LENGTH
from errors import AuthLockedError, InvalidLengthError, PasswordMismatchError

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

    def is_locked(self) -> bool:
        """
        اگر فرصت‌ها تمام شده باشد، True برمی‌گرداند
        """
        return self.tries_left <= 0

    def check(self, password: str) -> bool:
        """
        رمز اصلی را بررسی می‌کند و در صورت اشتباه بودن یک فرصت کم می‌کند
        """
        if self.is_locked():
            raise AuthLockedError("ورود قفل شده است")
        if password == self._master:
            return True
        self.tries_left -= 1
        return False
        
    def create_master(self,password: str,confirm: str) -> str:
        """
        در اولین اجرا رمز اصلی را تعریف می‌کند
        کاربر باید رمز را دو بار وارد کرده باشد
        """
        if len(password) < MIN_MASTER_LENGTH:
            raise InvalidLengthError(f"طول رمز اصلی باید حداقل {MIN_MASTER_LENGTH} کاراکتر باشد")
        if password != confirm:
            raise PasswordMismatchError("رمز وارد شده با تکرار آن یکسان نیست")
        self._master = password
        return password

if __name__ == "__main__":
    # تست ساده برای مطمئن شدن از درست کار کردن توابع
    auth1 = MasterAuth(None)
    print("اولین اجرا؟",auth1.is_first_run())          # باید True باشد

    auth2 = MasterAuth("mypassword123")
    print("اولین اجرا؟",auth2.is_first_run())          # باید False باشد

    auth3 = MasterAuth(None)
    result = auth3.create_master("password1","password1")
    print("رمز ساخته شده:",result)                     # باید password1 چاپ شود