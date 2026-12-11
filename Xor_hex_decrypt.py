# 1. Make variables for key and cipher text, and print the message
key = ""
cipher_text = ""
print("enter key and cipher text ")

# 2. Take input from user for both key and cipher text one by one
key = input("Enter key: ").strip()
cipher_text = input("Enter cipher text (hex): ").strip()

# 3 & 4. Change hex cipher text to bytes and store in another variable
cipher_bytes = bytes.fromhex(cipher_text)

# 5. Decrypt using the entered key
# Convert key to a byte number (supports hex like 0x2a, number like 42, or character like *)
if key.lower().startswith("0x"):
    key_byte = int(key, 16)
elif key.isdigit():
    key_byte = int(key)
else:
    key_byte = ord(key[0])

decrypted_text = "".join(chr(b ^ key_byte) for b in cipher_bytes)

print("Decrypted text:", decrypted_text)
