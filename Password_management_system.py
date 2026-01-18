import hashlib
import base64

DATA_FILE = "passwords.txt"
MASTER_HASH_FILE = "master.hash"

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def encode_password(password):
    return base64.b64encode(password.encode()).decode()

def decode_password(encoded):
    return base64.b64decode(encoded.encode()).decode()

def set_master_password():
    password = input("Set master password: ")
    with open(MASTER_HASH_FILE, "w") as file:
        file.write(hash_password(password))
    print("✅ Master password set successfully\n")

def verify_master_password():
    if not os.path.exists(MASTER_HASH_FILE):
        set_master_password()

    password = input("Enter master password: ")
    with open(MASTER_HASH_FILE, "r") as file:
        stored_hash = file.read()

    if hash_password(password) == stored_hash:
        return True
    else:
        print("❌ Incorrect master password\n")
        return False

def add_password():
    site = input("Website: ")
    username = input("Username: ")
    password = input("Password: ")

    with open(DATA_FILE, "a") as file:
        file.write(f"{site},{username},{encode_password(password)}\n")

    print("✅ Password saved\n")

def view_passwords():
    try:
        with open(DATA_FILE, "r") as file:
            print("\nSaved Passwords")
            print("-" * 40)
            for line in file:
                site, user, pwd = line.strip().split(",")
                print(f"Site: {site}")
                print(f"User: {user}")
                print(f"Pass: {decode_password(pwd)}")
                print("-" * 40)
    except FileNotFoundError:
        print("⚠ No passwords found\n")

def search_password():
    search = input("Enter website name: ").lower()
    found = False

    try:
        with open(DATA_FILE, "r") as file:
            for line in file:
                site, user, pwd = line.strip().split(",")
                if site.lower() == search:
                    print("\n🔍 Password Found")
                    print(f"Site: {site}")
                    print(f"User: {user}")
                    print(f"Pass: {decode_password(pwd)}\n")
                    found = True
                    break
        if not found:
            print("❌ Website not found\n")
    except FileNotFoundError:
        print("⚠ No passwords found\n")

def main():
    if not verify_master_password():
        return

    while True:
        print("🔐 PASSWORD MANAGER")
        print("1. Add Password")
        print("2. View Passwords")
        print("3. Search Password")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_password()
        elif choice == "2":
            view_passwords()
        elif choice == "3":
            search_password()
        elif choice == "4":
            print("👋 Exiting")
            break
        else:
            print("❌ Invalid choice\n")

import os
main()
