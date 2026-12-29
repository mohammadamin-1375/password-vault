from auth import MasterAuth
from console_ui import get_text
from errors import VaultError
from logger import write_log
from storage import save_master


def login_flow(auth: MasterAuth) -> bool:
    if auth.is_first_run():
        while True:
            password = get_text("Master password: ")
            confirm = get_text("Repeat: ")

            try:
                password = auth.create_master(password, confirm)
                save_master(password)
                write_log("Master password created")
                print("Saved")
                return True
            except VaultError as error:
                print(f"Error: {error}")
                continue

    while not auth.is_locked():
        password = get_text("Master password: ")

        if auth.check(password):
            write_log("Successful login")
            print("Welcome")
            return True

        write_log("Failed login")
        print(f"Wrong password. Tries left: {auth.tries_left}")

    write_log("Authentication locked")
    print("Login locked")
    return False
