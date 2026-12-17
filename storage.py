import json
import os

from config import DATA_DIR , VAULT_FILE
from errors import CorruptFileError

Entry = tuple[str, str]

def ensure_data_dir() -> None:
    """اگر پوشه دیتا وجود نداره میسازه"""
    os.makedirs(DATA_DIR, exist_ok=True)
if __name__ == "__main__":
    ensure_data_dir()
    print("ok")