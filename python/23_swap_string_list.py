
lst = input("Enter comma-separated strings: ").split(",")
i, j = 0, len(lst)-1
lst[i], lst[j] = lst[j], lst[i]
print("Swapped list:", lst)
