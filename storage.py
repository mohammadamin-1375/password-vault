import json
import os

from config import DATA_DIR , VAULT_FILE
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
    items = read_json(path, [])
    entries = {}
    for item in items:
        entries[item["site"]] = (item["username"], item["password"])
    return entries, []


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