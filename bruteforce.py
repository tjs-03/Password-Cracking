import itertools
import string
import hashlib

target = input("Enter hash: ")

chars = string.ascii_lowercase + string.digits

for length in range(1,5):
    for attempt in itertools.product(chars, repeat=length):
        guess = ''.join(attempt)
        guess_hash = hashlib.sha256(guess.encode()).hexdigest()

    if guess_hash == target:
        print("Cracked:", guess)
        exit()
