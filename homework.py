import random
import time
from colorama import Fore

# eldata
name     = ["Ali", "Mustafa"]
year     = ["1990"]
football = ["Messi"]
car      = ["Nissan"]
cat      = ["Siri"]
son      = ["Ahmed"]

special_chars = ["@", "#", "_", "!", "$"]

def random_case(word):
    return ''.join(
        c.upper() if random.choice([True, False]) else c.lower()
        for c in word
    )

# password patterns :/
def generate_password():
    pattern = random.randint(1, 6)

    if pattern == 1:
        return random.choice(name) + random.choice(year) + str(random.randint(0, 9999))

    elif pattern == 2:
        return random.choice(football) + random.choice(special_chars) + random.choice(year)

    elif pattern == 3:
        return random.choice(car) + random.choice(special_chars) + random.choice(son)

    elif pattern == 4:
        return random.choice(cat) + str(random.randint(0, 9999)) + random.choice(special_chars)

    elif pattern == 5:
        return random_case(random.choice(name)) + str(random.randint(0, 9999))

    else:
        return (
            random_case(random.choice(name)) +
            random.choice(special_chars) +
            random.choice(football) +
            str(random.randint(0, 9999))
        )

# elmain program
def main():
    start_time = time.time()

    passwords = set()

    while len(passwords) < 100000:
        passwords.add(generate_password())

    with open("passwords.txt", "w") as file:
        for pwd in passwords:
            file.write(pwd + "\n")

    end_time = time.time()

    print(Fore.GREEN + "Successfully generated 100000 passwords! (hopefully)")
    print(Fore.YELLOW + "Saved to: passwords.txt")
    print(Fore.CYAN + f"time elapsed: {end_time - start_time:.2f} seconds")

if __name__ == "__main__":
    main()