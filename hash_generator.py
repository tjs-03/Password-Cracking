import hashlib
password = input("Enter password: ")
hash_value = hashlib.sha256(password.encode()).hexdigest()
print("Generated Hash:", hash_value)
