
lst = input("Enter items: ").split()
unique_lst = list(dict.fromkeys(lst))
print("Without duplicates:", unique_lst)
