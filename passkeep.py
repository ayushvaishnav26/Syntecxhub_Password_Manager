import json
import os
import hashlib
from getpass import getpass
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

DB_FILE = "passwords.json"

class PasswordManager:
    def __init__(self):
        self.key = self.get_master_password()
        self.data = self.load_data()

    def get_master_password(self):
        password = getpass("Enter master password: ")
        return hashlib.sha256(password.encode()).digest()

    def load_data(self):
        if not os.path.exists(DB_FILE):
            return []

        with open(DB_FILE, "rb") as f:
            encrypted = f.read()

        if not encrypted:
            return []

        iv = encrypted[:16]
        cipher = AES.new(self.key, AES.MODE_CBC, iv)

        try:
            decrypted = unpad(cipher.decrypt(encrypted[16:]), AES.block_size)
            return json.loads(decrypted.decode())
        except:
            print("❌ Wrong password or corrupted file")
            exit()

    def save_data(self):
        data_bytes = json.dumps(self.data).encode()
        cipher = AES.new(self.key, AES.MODE_CBC)
        ciphertext = cipher.encrypt(pad(data_bytes, AES.block_size))

        with open(DB_FILE, "wb") as f:
            f.write(cipher.iv + ciphertext)

    # ➕ Add
    def add(self):
        username = input("Username: ")
        password = input("Password: ")
        platform = input("Platform: ")

        self.data.append({
            "username": username,
            "password": password,
            "platform": platform
        })

        self.save_data()
        print("✅ Added successfully")

    # 👀 View
    def view(self):
        if not self.data:
            print("No records found")
            return

        for i, item in enumerate(self.data, 1):
            hidden_pass = "*" * len(item["password"])
            print(f"{i}. {item['username']} | {hidden_pass} | {item['platform']}")

    # 🔍 Search (NEW)
    def search(self):
        keyword = input("Search (platform/username): ").lower()

        results = [
            item for item in self.data
            if keyword in item["platform"].lower()
            or keyword in item["username"].lower()
        ]

        if not results:
            print("No match found")
            return

        for i, item in enumerate(results, 1):
            hidden_pass = "*" * len(item["password"])
            print(f"{i}. {item['username']} | {hidden_pass} | {item['platform']}")

    # ❌ Delete
    def delete(self):
        self.view()
        index = int(input("Enter number to delete: ")) - 1

        if 0 <= index < len(self.data):
            self.data.pop(index)
            self.save_data()
            print("✅ Deleted")
        else:
            print("Invalid choice")

    # 🔄 Menu
    def menu(self):
        while True:
            print("\n1. Add\n2. View\n3. Delete\n4. Search\n5. Exit")
            choice = input("Choose: ")

            if choice == "1":
                self.add()
            elif choice == "2":
                self.view()
            elif choice == "3":
                self.delete()
            elif choice == "4":
                self.search()
            elif choice == "5":
                break
            else:
                print("Invalid choice")

if __name__ == "__main__":
    app = PasswordManager()
    app.menu()
	