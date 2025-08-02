
lst = list(map(int, input("Enter list: ").split()))
print("After removing even numbers:", [i for i in lst if i % 2 != 0])
