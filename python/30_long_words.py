
words = input("Enter words: ").split()
n = int(input("Enter minimum length: "))
print("Long words:", [w for w in words if len(w) > n])
