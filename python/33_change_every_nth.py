
lst = list(map(int, input("Enter list: ").split()))
n = int(input("Enter n: "))
for i in range(n-1, len(lst), n):
    lst[i] += 1
print("Modified list:", lst)
