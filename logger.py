#‌برای ثبت لاگ

from datetime import datetime
from config import LOG_FILE #  رو درست کرده باشید از قبلdata حواستون باشه که پوشه   

def write_log (message: str , path: str = LOG_FILE) -> None:
    """ثبت پیام در فایل لاگ"""
    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")#زمان رو تبدیل به رشته میکنه
    with open(path , "a" , encoding="utf-8") as f:
        f.write(f'[{time}] {message}\n')#داخل فایل لاگ مینویسه
        
        
        
#inquiline was here!     فایل logger کامیت شد  

        