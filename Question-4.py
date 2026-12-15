def remove(st):
    n=int(input("Enter the index number:"))
    a=""
    for i in range(len(st)):
        if i!=n:
            a+=st[i]
    return a

s=input("Enter the string:")
print("The string after removing the character at index number is:",remove(s))