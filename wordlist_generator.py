# Automatic Wordlist Generator

names = ["tejas", "tjs", "admin", "user"]
numbers = ["123", "1234", "12345", "2008", "007", "786", "111", "000"]

with open("wordlist.txt", "w") as file:
    for name in names:
        file.write(name + "\n")

    for num in numbers:
        file.write(name + num + "\n")
        file.write(num + name + "\n")

    for num in numbers:
        file.write(num + "\n")

print("Wordlist generated successfully!")
