import json
import hashlib
import os

ADMIN_FILE = "database/admin.json"


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def load_admin():
    default_admin = {
        "username": "admin",
        "password": hash_password("1234")
    }

    if not os.path.exists(ADMIN_FILE):
        save_admin(default_admin)
        return default_admin

    with open(ADMIN_FILE, "r") as file:
        admin = json.load(file)

    if "username" not in admin or "password" not in admin:
        save_admin(default_admin)
        return default_admin

    return admin


def save_admin(admin):
    with open(ADMIN_FILE, "w") as file:
        json.dump(admin, file, indent=4)


def login():
    admin = load_admin()

    username = input("Username: ")
    password = input("Password: ")

    if username == admin["username"] and hash_password(password) == admin["password"]:
        print("Login successful!")
        return True

    print("Invalid credentials.")
    return False


def change_password():
    admin = load_admin()

    current_password = input("Enter current password: ")

    if hash_password(current_password) != admin["password"]:
        print("Incorrect current password.")
        return

    new_password = input("Enter new password: ")
    confirm_password = input("Confirm new password: ")

    if new_password != confirm_password:
        print("Passwords do not match.")
        return

    admin["password"] = hash_password(new_password)
    save_admin(admin)

    print("Password changed successfully!")