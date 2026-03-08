# Hash Cracker

A simple command-line tool to crack MD5 and SHA256 password hashes using dictionary attacks.

## What It Does

This script takes a password hash (either MD5 or SHA256) and compares it against a wordlist to find the original password. It's useful for testing password security or recovering forgotten passwords in controlled environments.

## Features

- **Support for two hash types**: MD5 (32 characters) and SHA256 (64 characters)
- **Dictionary-based cracking**: Uses a provided wordlist to attempt password matches
- **Performance metrics**: Shows number of attempts and time taken to complete the search
- **Color-coded output**: Easy-to-read terminal output with colored status messages

## Requirements

- Python 3.x
- A wordlist file (text file with one password per line)

## Usage

```bash
python3 hash.py
```

The script will prompt you for:
1. **Hash value**: The MD5 or SHA256 hash you want to crack
2. **Wordlist path**: Path to your password wordlist file

### Example

```bash
$ python3 hash.py
Enter hash (MD5 or SHA256): 5d41402abc4b2a76b9719d911017c592
Enter wordlist path: /path/to/wordlist.txt

========== PASSWORD FOUND ==========
Password: hello
====================================
Attempts: 42
Time taken: 0.03 seconds
```

## How It Works

1. Detects hash type based on length (32 chars = MD5, 64 chars = SHA256)
2. Reads the wordlist line by line
3. Hashes each password with the detected algorithm
4. Compares each generated hash against the target hash
5. Reports the result with statistics

## Limitations

- Only works with MD5 and SHA256 hashes
- Speed depends on wordlist size and system performance
- Wordlist must contain the actual password to succeed
- No salted hash support

## Notes

- This tool is for educational purposes and authorized security testing only
- Always ensure you have permission before attempting to crack any hashes
- For faster cracking of common hashes, consider specialized tools like Hashcat or John the Ripper

## License

Educational use only
