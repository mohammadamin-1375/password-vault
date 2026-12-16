#برای ارتباط با کاربر
#دقت کنید شماها نباید داخل کدتون پرینت یا اینپوت بزارید پس اگر چیزی میخواستید که نبود بهم بگید اضافه کنم


def get_int(prompt: str, min_value: int = None, max_value: int = None) -> int: # نحوه استفادتون باید اینجوری باشه number = get_int("Enter your age: ", 1, 100)
    """از یوزر عدد میگیره و چک میکنه که داخل محدوده باشه"""
    user_input = input(prompt)
    number = int(user_input)
    
