import json
import os
from service.auth import save_admin
from service.owner import load_owners
from datetime import datetime


LANDS_FILE = "database/lands.json"
TRANSFER_FILE = "database/transfers.json"

def load_lands():
    if not os.path.exists(LANDS_FILE):
        return []

    with open(LANDS_FILE, "r") as file:
        return json.load(file)


def save_lands(lands):
    with open(LANDS_FILE, "w") as file:
        json.dump(lands, file, indent=4)


def load_transfers():
    if not os.path.exists(TRANSFER_FILE):
        return []

    with open(TRANSFER_FILE, "r") as file:
        return json.load(file)
    
def save_transfers(transfers):
    with open(TRANSFER_FILE, "w") as file:
        json.dump(transfers, file, indent=4)

def register_land():
    lands = load_lands()
    owners = load_owners()

    plot_id = input("Enter Plot ID: ")

    for land in lands:
        if land["plot_id"] == plot_id:
            print("Error: Plot ID already exists.")
            return

    location = input("Enter Location: ")
    size = input("Enter Land Size: ")
    owner_id = input("Enter Owner ID: ")

    owner_exists = False
    for owner in owners:
        if owner["owner_id"] == owner_id:
            owner_exists = True
            break

    if not owner_exists:
        print("Error: Owner does not exist.")
        return

    land = {
        "plot_id": plot_id,
        "location": location,
        "size": size,
        "owner_id": owner_id,
        "status": "Owned",
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    lands.append(land)
    save_lands(lands)

    print("Land registered successfully!")

def view_lands():
    lands = load_lands()

    if not lands:
        print("No lands found.")
        return

    print("\n---- LAND RECORDS ----")

    for land in lands:
        print(f"""
        Plot ID   : {land['plot_id']}
        Location  : {land['location']}
        Size      : {land['size']}
        Owner ID  : {land['owner_id']}
        Status    : {land['status']}
        ----------------------------
        """)


def search_land():
    lands = load_lands()

    plot_id = input("Enter Plot ID to search: ")

    for land in lands:
        if land["plot_id"] == plot_id:
            print("\nLand Found!")
            print(land)
            return

    print("Land not found.")


def update_land():
    lands = load_lands()
    plot_id = input("Enter Plot ID to update: ")

    for land in lands:
        if land["plot_id"] == plot_id:
            land["location"] = input("New Location: ")
            land["size"] = input("New Size: ")
            land["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            save_lands(lands)
            print("Land updated successfully!")
            return

    print("Land not found.")


def delete_land():
    lands = load_lands()
    plot_id = input("Enter Plot ID to delete: ")

    for land in lands:
        if land["plot_id"] == plot_id:
            lands.remove(land)
            save_lands(lands)
            print("Land deleted successfully!")
            return

    print("Land not found.")


def transfer_ownership():
    lands = load_lands()
    transfers = load_transfers()
    owners = load_owners()

    plot_id = input("Enter Plot ID: ")
    reason = input("Enter transfer reason: ") # e.g:: Sale, Inheritance, Gift, Court order etc

    for land in lands:
        if land["plot_id"] == plot_id:
            old_owner = land["owner_id"]
            new_owner = input("Enter New Owner ID: ")

            owner_exists = False
            for owner in owners:
                if owner["owner_id"] == new_owner:
                    owner_exists = True
                    break

            if not owner_exists:
                print("Error: New owner does not exist.")
                return

            land["owner_id"] = new_owner
            land["status"] = "Transferred"
            land["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            transfer_record = {
                "plot_id": plot_id,
                "from_owner": old_owner,
                "to_owner": new_owner,
                "reason": reason,
                "transferred_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }

            transfers.append(transfer_record)

            save_lands(lands)
            save_transfers(transfers)

            print("Ownership transferred successfully!")
            return

    print("Land not found.")


def view_transfer_history():
    transfers = load_transfers()
    owners = load_owners()

    if not transfers:
        print("No transfer history found.")
        return

    owner_map = {}

    for owner in owners:
        owner_map[owner["owner_id"]] = owner["name"]

    print("\n===== TRANSFER HISTORY =====")

    for transfer in transfers:
        from_owner_name = owner_map.get(transfer["from_owner"], "Unknown")
        to_owner_name = owner_map.get(transfer["to_owner"], "Unknown")

        print(f"""
        Plot ID     : {transfer['plot_id']}
        From Owner  : {from_owner_name}
        To Owner    : {to_owner_name}
        Reason         : {transfer['reason']}
        Transferred At : {transfer['transferred_at']}
        ------------------------------
        """)

def generate_report():
    lands = load_lands()
    transfers = load_transfers()

    total_lands = len(lands)
    total_transfers = len(transfers)

    locations = {}

    for land in lands:
        loc = land["location"]

        if loc in locations:
            locations[loc] += 1
        else:
            locations[loc] = 1

    print("\n===== SYSTEM REPORT =====")
    print(f"Total Lands: {total_lands}")
    print(f"Total Transfers: {total_transfers}")

    print("\nLands by Location:")

    for location, count in locations.items():
        print(f"{location}: {count}")

