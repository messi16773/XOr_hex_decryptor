# XOr_hex_decryptor
Simple python tool for single byte xor decryption of hex string in capture the flag cryptography challenge 
## Features
- Prompts dynamically for a decryption key and hexadecimal ciphertext at runtime (no hardcoded challenge values in the script).
- Accepts keys in three formats:
  - Hexadecimal (e.g., 0x2a)
  - Decimal integer (e.g., 42)
  - Single ASCII character (e.g., *)
- Cleans accidental leading/trailing whitespace or newlines using .strip().
- Converts hex ciphertext into raw bytes using bytes.fromhex() and applies single-byte XOR decryption.

## How to Run
1. Ensure Python 3 is installed.
2. Run the script from your terminal or Python environment:
3. python3 Xor_hex_decrypt.py
   
![Mission 04 XOR Decryption Proof](Screenshot_20261211-073049.jpg)

the image doesn't show the flag astuEC{xor_need_a_key} because i run the code on my phone and the console space wasn't enough to take the ciphertext in one line.
