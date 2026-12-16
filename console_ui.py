#برای ارتباط با کاربر
#دقت کنید شماها نباید داخل کدتون پرینت یا اینپوت بزارید پس اگر چیزی میخواستید که نبود بهم بگید اضافه کنم
from config import MIN_PASSWORD_LENGTH, MAX_PASSWORD_LENGTH
from errors import InvalidLengthError

def get_int(prompt: str) -> int:
    """دریافت یک عدد از کاربر با بررسی طول رمز عبور"""
    while True:
        try:
            number = int(input(prompt))
            if number < MIN_PASSWORD_LENGTH or number > MAX_PASSWORD_LENGTH:
                raise InvalidLengthError(
                    f"طول رمز باید بین {MIN_PASSWORD_LENGTH} و {MAX_PASSWORD_LENGTH} باشد."
                )
            return number
        except ValueError:
            print(" یک عدد معتبر وارد کنید.")
        except InvalidLengthError as error:
            print(error)

#دریافت متن

def get_text(prompt: str) -> str:
    """گرفتن یک متن از کاربر"""
    while True:
        user_text = input(prompt).strip()
        if user_text:
            return user_text
        else:
            print("بخش متنی رو نمیتونید خالی بزارید لطفا متن وارد کنید.")
            
            

    
      
    
