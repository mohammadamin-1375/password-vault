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


if __name__ == "__main__":
    ensure_data_dir()
    print("ok")
    write_json("data/test.json", [{"site": "گوگل"}])

