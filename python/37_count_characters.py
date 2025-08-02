
s = input("Enter a string: ")
char_count = {char: s.count(char) for char in set(s)}
print("Character frequencies:", char_count)
