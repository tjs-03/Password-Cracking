name = input("Enter name: ")
dob = input("Enter birth year: ")

passwords = [
name,
name+"123",
name+"@123",
name+dob,
name.capitalize()+"@"+dob,
name+"@"+dob ]

with open("wordlist.txt","w") as f:
    for p in passwords:
        f.write(p+"\n")

print("Wordlist generated -> wordlist.txt")
