def shift_char(c, key):
    if c.isalpha():
        return chr(((ord(c) - ord('A') + key) % 26) + ord('A'))
    else:
        return c

def enc(msg, key):
    return ''.join(shift_char(c.upper(), key) for c in msg)

def dec(msg, key):
    return ''.join(shift_char(c.upper(), -key) for c in msg)

msgs = { "HELLO WORLD": 3,
         "SECURITY IS IMPORTANT": 7,
         "CRYPTOGRAPHY IS FUN": 4,
         "WELCOME TO THE LAB ": 10,
         "KEEP YOUR PASSWORD SAFE": 13,
         "DATA ENCRYPTION PROJECT": 5}
i=1
for msg, key in msgs.items():
    print(f"message #{i}: {msg}")
    print(f"Shift Key: {key}")
    encrypted = enc(msg, key)
    decrypted = dec(encrypted, key)
    print("Encrypted: ", encrypted)
    print("Decrypted", decrypted)
    print()
    i+=1

print("---------------------------------------------------------------------------")

def vigenere_enc(msg, key):
    j=0
    encrypted = []
    key_length = len(key)
    for c in msg:
        if c.isalpha():
            key_char = key[j % key_length]
            encrypted.append(shift_char(c.upper(), ord(key_char) - ord('A')))
            j+=1
        else:
            encrypted.append(c)
    return ''.join(encrypted)

def vigenere_dec(msg, key):
    j=0
    decrypted = []
    key_length = len(key)
    for c in msg:
        if c.isalpha():
            key_char = key[j % key_length]
            decrypted.append(shift_char(c.upper(), -ord(key_char) + ord('A')))
            j+=1
        else:
            decrypted.append(c)
    return ''.join(decrypted)

msgs_vigenere = { "HELLO WORLD": "LEMON",
         "SECURITY IS IMPORTANT": "WATER",
         "CRYPTOGRAPHY IS FUN": "MANGO",
         "WELCOME TO THE LAB ": "CLOUD",
         "KEEP YOUR PASSWORD SAFE": "TIGER",
         "DATA ENCRYPTION PROJECT": "BRAIN"}

i=1
for msg, key in msgs_vigenere.items():
    print(f"message #{i}: {msg}")
    print(f"vigenere Key: {key}\n")
    encrypted = vigenere_enc(msg, key)
    decrypted = vigenere_dec(encrypted, key)
    print("Encrypted: ", encrypted)
    print("Decrypted", decrypted)
    print("\n\n")
    i+=1