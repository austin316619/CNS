# put pip install pycryptodome in terminal
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad

key = get_random_bytes(16)
cipher = AES.new(key, AES.MODE_CBC)

with open("data.txt", "rb") as f:
    data = f.read()

ct_bytes = cipher.encrypt(pad(data, AES.block_size))

with open("enc.txt", "wb") as f:
    f.write(cipher.iv + ct_bytes)

with open("enc.txt", "rb") as f:
    iv = f.read(16)
    ct = f.read()
    cipher_dec = AES.new(key, AES.MODE_CBC, iv)
    pt = unpad(cipher_dec.decrypt(ct), AES.block_size)

with open("dec.txt", "wb") as f:
    f.write(pt)

print("Encrypted file created: enc.txt")
print("Decrypted file created: dec.txt")
