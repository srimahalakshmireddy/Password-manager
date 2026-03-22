import json
import random
import string
import base64

FILE = "passwords.json"

# 🔐 --------- SIMPLE ENCODING ----------
def encode(text):
    return base64.b64encode(text.encode()).decode()

def decode(text):
    return base64.b64decode(text.encode()).decode()

# 📂 --------- FILE HANDLING ----------
def load_data():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except:
        return {}

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

# 🔑 --------- MASTER PASSWORD ----------
MASTER_PASSWORD = "1234"

def login():
    for i in range(3):
        mp = input("Enter Master Password: ")
        if mp == MASTER_PASSWORD:
            print("✅ Access Granted")
            return True
        else:
            print("❌ Wrong Password")
    print("🔒 Too many attempts!")
    return False

# ➕ --------- ADD PASSWORD ----------
def add_password():
    website = input("Enter Website: ")
    username = input("Enter Username: ")
    password = input("Enter Password: ")

    print("Strength:", check_strength(password))

    data = load_data()
    data[website] = {
        "username": username,
        "password": encode(password)
    }

    save_data(data)
    print("✅ Saved Successfully!")

# 👁️ --------- VIEW PASSWORDS ----------
def view_passwords():
    data = load_data()
    if not data:
        print("⚠️ No data found")
        return

    for site, info in data.items():
        print(f"{site} -> {info['username']} / {decode(info['password'])}")

# 🔍 --------- SEARCH ----------
def search_password():
    website = input("Enter website: ")
    data = load_data()

    if website in data:
        info = data[website]
        print(f"Found: {info['username']} / {decode(info['password'])}")
    else:
        print("❌ Not Found")

# 🔐 --------- PASSWORD GENERATOR ----------
def generate_password():
    length = int(input("Enter length: "))
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    password = ''.join(random.choice(chars) for _ in range(length))
    print("Generated:", password)

# 💪 --------- STRENGTH CHECK ----------
def check_strength(password):
    if len(password) < 6:
        return "Weak"
    elif (any(c.isdigit() for c in password) and
          any(c.isupper() for c in password) and
          any(c in "!@#$%^&*" for c in password)):
        return "Strong"
    else:
        return "Medium"

# 📋 --------- MAIN ----------
def main():
    if not login():
        return

    while True:
        print("\n===== PASSWORD MANAGER =====")
        print("1. Add")
        print("2. View")
        print("3. Search")
        print("4. Generate")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_password()
        elif choice == "2":
            view_passwords()
        elif choice == "3":
            search_password()
        elif choice == "4":
            generate_password()
        elif choice == "5":
            print("👋 Bye!")
            break
        else:
            print("❌ Invalid choice")

main()
