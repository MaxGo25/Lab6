str1 = set(map(int, input("Enter the string of numbers 1: ").split()))
str2 = set(map(int, input("Enter the string of numbers 2: ").split()))

only_str1 = sorted(set(str1) - set(str2))
only_str2 = sorted(set(str2) - set(str1))

print(*only_str1)
print(*only_str2)

