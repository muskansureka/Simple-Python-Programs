
from functools import reduce
lst = list(map(int, input("Enter numbers: ").split()))
product = reduce(lambda x, y: x * y, lst)
print("Product:", product)
