import math

password = input("Enter password: ")

length = len(password)
entropy = length * math.log2(94)

print("Length:", length)
print("Entropy:", entropy)

if length < 8:
    print("Weak Password")

elif entropy < 40:
    print("Medium Password")

else:
    print("Strong Password")
