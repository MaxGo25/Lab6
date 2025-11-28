str1 = input("Enter the string 1: ")
str2 = input("Enter the string 2: ")

set1 = set(str1.split())
set2 = set(str2.split())

common_words = set1 & set2
print(" ".join(common_words))

