import itertools
import random
import string
from pathlib import Path

OUTPUT_FILE = "infinite_strong_passwords.txt"
SPECIAL_CHARS = "!@#$%^&*()_+-=[]{}|;:,.<>?"

LEET_MAP = {
    'a': ['@', '4'], 'e': ['3'], 'i': ['1', '!'],
    'o': ['0'], 's': ['5', '$'], 't': ['7']
}

def apply_leet(word):
    result = ""
    for char in word.lower():
        if char in LEET_MAP and random.random() < 0.4:
            result += random.choice(LEET_MAP[char])
        else:
            result += char
    return result

def has_upper(p): return any(c.isupper() for c in p)
def has_lower(p): return any(c.islower() for c in p)
def has_digit(p): return any(c.isdigit() for c in p)
def has_special(p): return any(c in SPECIAL_CHARS for c in p)

def enforce_strong(password):
    if len(password) < 8:
        password += "2025"
    if not has_upper(password):
        password = password[0].upper() + password[1:] if len(password) > 1 else password.upper()
    if not has_digit(password):
        password += "1"
    if not has_special(password):
        password += random.choice(SPECIAL_CHARS)
    return password

def read_list(filename, default=None):
    if Path(filename).exists():
        with open(filename, 'r', encoding='utf-8') as f:
            lines = [line.strip() for line in f if line.strip()]
        print(f"file {filename} Road ({len(lines)} Items) ✓")
        return lines
    else:
        print(f"file{filename} Not founded I will use internal list ")
        return default or []


default_names = ["Liam", "Olivia", "Noah", "Emma", "Oliver", "Ava", "Sophia", "Mateo", "Isabella", "Lucas"]
default_pets = ["Luna", "Bella", "Max", "Lucy", "Charlie", "Cooper", "Daisy", "Milo", "Bailey", "Sadie"]
default_common = ["password", "123456", "qwerty", "admin", "letmein", "welcome", "iloveyou", "princess"]
default_years = [str(y) for y in range(1980, 2026)] + ["00","01","02","23","24","25"]

names = read_list('names.txt', default_names)
pets = read_list('pets.txt', default_pets)         
common_passwords = read_list('commonPass.txt', default_common)
years = read_list('years.txt', default_years)

all_bases = names + pets + common_passwords

print("this script is making strong PssWords!!!")
print("ctl + c to stop it ")
print("─" * 50)

with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
    count = 0
    try:
        while True:  
            
            choice = random.choice([
                "single",      
                "with_year",   
                "double",     
                "triple"       
            ])

            if choice == "single":
                word = random.choice(all_bases)
                variants = [
                    word.capitalize() + "2025!",
                    apply_leet(word) + "1@",
                    word + random.choice(years) + "!",
                    enforce_strong(word + random.choice(SPECIAL_CHARS) + "123")
                ]

            elif choice == "with_year":
                base = random.choice(names + pets)
                year = random.choice(years)
                variants = [
                    base.capitalize() + year + "!",
                    apply_leet(base) + year + "@",
                    year + base.capitalize() + "1"
                ]

            elif choice == "double":
                a = random.choice(all_bases)
                b = random.choice(all_bases)
                variants = [
                    a.capitalize() + b + "!",
                    b + a.capitalize() + "123",
                    apply_leet(a) + b + "@"
                ]

            else:  
                n = random.choice(names)
                p = random.choice(pets)
                y = random.choice(years[:20])
                variants = [
                    n.capitalize() + p + y + "!",
                    p + n + y + "@2025"
                ]

            
            for pwd in variants:
                strong_pwd = enforce_strong(pwd)
                if len(strong_pwd) >= 8 and has_upper(strong_pwd) and has_lower(strong_pwd) and has_digit(strong_pwd) and has_special(strong_pwd):
                    f.write(strong_pwd + "\n")
                    count += 1
                    if count % 1000 == 0:
                        print(f"{count:,} it continues ...")

    except KeyboardInterrupt:
        print("\n\n The End ! ")
        print(f"{count:,} Strong pass creates")
        print(f"They are in{OUTPUT_FILE}")
        
