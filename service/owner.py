import json
import os

OWNERS_FILE = "database/owners.json"


def load_owners():
    if not os.path.exists(OWNERS_FILE):
        return []

    with open(OWNERS_FILE, "r") as file:
        return json.load(file)


def save_owners(owners):
    with open(OWNERS_FILE, "w") as file:
        json.dump(owners, file, indent=4)


def register_owner():
    owners = load_owners()

    owner_id = input("Enter Owner ID: ")

    for owner in owners:
        if owner["owner_id"] == owner_id:
            print("Error: Owner ID already exists.")
            return

    name = input("Enter Owner Name: ")
    phone = input("Enter Phone Number: ")

    owner = {
        "owner_id": owner_id,
        "name": name,
        "phone": phone
    }

    owners.append(owner)
    save_owners(owners)

    print("Owner registered successfully!")

    
def view_owners():
    owners = load_owners()

    if not owners:
        print("No owners found.")
        return

    print("\n===== OWNERS =====")

    for owner in owners:
        print(f"""
        Owner ID : {owner['owner_id']}
        Name     : {owner['name']}
        Phone    : {owner['phone']}
        --------------------------
        """)