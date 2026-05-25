import hashlib

password = "1234"

hashed = hashlib.sha256(password.encode()).hexdigest()

print(hashed)