
from collections import Counter
lst = input("Enter elements: ").split()
k = int(input("Enter k: "))
freq = Counter(lst)
print("Frequent elements:", [key for key, val in freq.items() if val > k])
