# Password Generator

Simple CLI-based password generator written in Python.

## Features

- Generate passwords of custom length
- Option to include:
  - lowercase letters
  - uppercase letters
  - digits
  - special characters
- Ensures at least one character from each selected group
- Basic input validation

## How it works

The user is prompted to:
1. Enter desired password length
2. Choose which character types to include

The program then generates a random password based on the selected options.


## Example
```
=== Password Generator ===
Enter password length: 12
Include lowercase letters? (y/n): y
Include uppercase letters? (y/n): y
Include digits? (y/n): y
Include special characters? (y/n): n

Generated password: aK9dL2mP8qRs 