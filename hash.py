#!/usr/bin/python3



import hashlib

import time



GREEN = "\033[32m"

RED   = "\033[31m"

CYAN  = "\033[36m"

YELLOW= "\033[33m"

RESET = "\033[0m"



hash_value = input("Enter hash (MD5 or SHA256): ").strip().lower()

wordlist_path = input("Enter wordlist path: ").strip()



if len(hash_value) == 32:

    hash_type = "md5"

elif len(hash_value) == 64:

    hash_type = "sha256"

else:

    print(f"{RED}Unknown hash type (must be 32 or 64 chars){RESET}")

    exit()



found = False

attempts = 0



start_time = time.time()



with open(wordlist_path, "r", errors="ignore") as f:

    for password in f:

        password = password.strip()

        if not password:

            continue



        attempts += 1



        if hash_type == "md5":

            hashed_pass = hashlib.md5(password.encode()).hexdigest()

        else:

            hashed_pass = hashlib.sha256(password.encode()).hexdigest()



        if hashed_pass == hash_value:

            print(f"\n{CYAN}========== PASSWORD FOUND =========={RESET}")

            print(f"{GREEN}Password:{password}{RESET}")

            print(f"{CYAN}===================================={RESET}")

            found = True

            break



end_time = time.time()

elapsed = end_time - start_time



if not found:

    print(f"\n{RED}========== PASSWORD NOT FOUND =========={RESET}")



print(f"{CYAN}Attempts:{RESET} {attempts}")

print(f"{CYAN}Time taken:{RESET} {elapsed:.2f} seconds\n")

