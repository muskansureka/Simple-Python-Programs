
import random
import string
password = ''.join(random.choices(string.ascii_letters + string.digits + string.punctuation, k=8))
print("Generated Strong Password:", password)
