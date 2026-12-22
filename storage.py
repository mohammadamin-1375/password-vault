import json
import os

from config import DATA_DIR, MASTER_FILE , VAULT_FILE
from errors import CorruptFileError

Entry = tuple[str, str]


def ensure_data_dir() -> None:
    """اگر پوشه دیتا وجود نداره میسازه"""
    os.makedirs(DATA_DIR, exist_ok=True)


def write_json(path: str , data:list | dict) -> None:
    """داده را در فایل جیسن مینویسد"""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def read_json(path: str, default: list | dict) -> list | dict:
    """فایل جیسن میخونه. اگر فایل وجود نداشت میسازه"""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        write_json(path,default)
        return default
    except json.JSONDecodeError:
        raise CorruptFileError("فایل خراب است")


def save_vault(entries: dict[str, Entry], path: str = VAULT_FILE) -> None:
    """رمز هارو در فایل ذخیره میکنه. چون جیسن تاپل نداره پس هر رمز را به دیکشنری تبدیل میکنیم"""
    result = []
    for site, (username, password) in entries.items():
        result.append({"site": site, "username": username, "password":  password})
    write_json(path, result)


def load_vault(path: str = VAULT_FILE) -> tuple[dict[str, Entry], list[str]]:
    """فایل را میخواند و دیکشنری رمز ها و لیست هشدارها رو برمیگردونه"""
    try:
        data = read_json(path, [])
    except CorruptFileError:
        return {}, ["فایل خراب است"]
    if not isinstance(data, list):
        return {}, ["فایل خراب است"]
    entries = {}
    warnings = []
    for number, item in enumerate(data,start=1):
        try:
            site = item["site"].strip().lower()
            username = item["username"]
            password = item["password"]
            if not site or not username or not password:
                raise ValueError("مقدار خالی")
            entries[site]= (username, password)
        except(KeyError, TypeError, ValueError):
            warnings.append(f"رکورد {number} خراب هست")
    return entries, warnings


def save_master(password: str, path: str = MASTER_FILE) -> None:
    """رمز اصلی را در فایل ذخیره میکنیم"""
    write_json(path, {"master": password})


def load_master(path: str = MASTER_FILE) -> str | None:
    """رمز اصلی فایل را میخواند و اگر نبود none برمیگرداند"""
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data["master"]
    except (FileNotFoundError , json.JSONDecodeError, KeyError, TypeError):
        return None

if __name__ == "__main__":
    ensure_data_dir()
    print("ok")
    write_json("data/test.json", [{"site": "گوگل"}])
    print(read_json("data/test.json", []))
    print(read_json("data/missing.json", []))
    save_vault({"github": ("demo_dev", "XK9")})
    entries, warnings = load_vault()
    print(entries)
    print(warnings)
    save_master("password1")
    print(load_master("data/no_master.json"))
    print(load_master())