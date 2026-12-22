#برای ارتباط با کاربر
#دقت کنید شماها نباید داخل کدتون پرینت یا اینپوت بزارید پس اگر چیزی میخواستید که نبود بهم بگید اضافه کنم

def get_int(prompt: str, min_value: int, max_value: int) -> int:
    """گرفتن عدد از کاربر و چک کردن درست بودن عدد"""
    while True:
        user_input = input(prompt).strip()
        if user_input == "":
            print("لطفا یک عدد وارد کن")
            continue
        try:
            number = int(user_input)
        except ValueError:
            print("ورودی باید عدد باشه دوباره تلاش کن.")
            continue
        if number < min_value or number > max_value:
            print(f"عدد باید بین {min_value} و {max_value} باشه")
        else:
            return number
#دریافت متن

def get_text(prompt: str) -> str:
    """گرفتن یک متن از کاربر"""
    while True:
        user_text = input(prompt).strip()
        if user_text:
            return user_text
        else:
            print("بخش متنی رو نمیتونید خالی بزارید متن وارد کنید.")
            
#دریافت بولین

def ask_yes_no(prompt: str) -> bool:
    """پرسیدن سوال بله یا خیر از کاربر"""
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("y", "yes", "بله", "اره", "آره"):
            return True

        elif answer in ("n", "no", "خیر", "نه"):
            return False
        else:
            print(" فقط y یا n وارد کنید.")




#مرحله دوم
#قایم کردن پسورد با ستاره
def mask(password: str) -> str:
    """قایم کردن پسورد با ستاره"""
    return '*' * len(password)




#چاپ جدول
def print_table(headers: list[str], rows: list[tuple]) -> None:
    """چاپ جدول با هدر و ردیف ها"""
    widths = [len(header) for header in headers]
    for row in rows:
        for index, value in enumerate(row):
            widths[index] = max(widths[index], len(str(value)))
    print(" | ".join(headers[index].ljust(widths[index]) for index in range(len(headers))))
    print("+".join("-" * (width + 1) for width in widths))
    for row in rows:
        print(" | ".join(str(value).ljust(widths[index]) for index, value in enumerate(row)))




def show_warnings(warnings: list[str]) -> None:
    """هر هشدار را با یک علامت ⚠️ چاپ می کند"""
    for warning in warnings:
        print(f"⚠️ {warning}")

#inquiline was here!

    
