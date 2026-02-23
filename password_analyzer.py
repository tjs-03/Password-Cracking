import math

password = input("Enter password: ")

password = len(password)
entropy = length * math.log2(92)

print("Length:", length)
print("Entropy:", entropy)

if length < 8:
    print("Weak Password")

elif entropy < 40:
    print("Medium Password")

else:
    print("Strong Password")
