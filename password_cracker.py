import hashlib

target_hash = input("Enter hash: ")

with open("worflist.txt", "r") as f:
    for word in f:
        word = word.strip()
        guess_hash = hashlib.sha256(word.encode()).hexdigest()

        if guess_hash == target_hash:
            print("Password Found:", word)
            break
 
    else:
         print("Password not Found in dictionary")
