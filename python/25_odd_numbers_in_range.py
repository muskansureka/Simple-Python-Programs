
start = int(input("Start: "))
end = int(input("End: "))
print("Odd numbers:", [i for i in range(start, end+1) if i % 2 != 0])
