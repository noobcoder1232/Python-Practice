
""" for i in range(1, 11):
    print(i)
    
for i in range(1, 20):
    if i % 2 == 0:
        print(i) """
        
""" n = int(input("Enter a number: "))
total = 0
for i in range(1, n):
    total += i
print(total) """

""" n = int(input("enter a number to print its multiplication table: "))
for i in range(1, 11):
    print(n, "x", i, "=", n * i)
    
p = input("Enter a word: ")
print(p[::-1]) """

""" p = input("Enter a string: ")
for i in p:
    if i in 'aeiouAEIOU':
        print(i) """
        
""" s = input("Enter a string: ")
dict = {}

for i in s:
    if i not in dict:
        dict[i] = 1
    else:
        dict[i] += 1
        
print(dict) """

a = input("enter a string: ")
for i in a:
    if a[::-1] == a:
        print("palindrome")
        break
    else:
        print("not a palindrome")
        break