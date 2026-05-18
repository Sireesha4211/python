# 1.  Write a program to find the largest number in a list.

l=list(map(int,input().split()))
h=float("-inf")
for i in range(len(l)):
    if l[i]>h:
        h=l[i]
print(h)

# 2. Write a program to find the smallest number in a list.

l=list(map(int,input().split()))
s=float("inf")
for i in range(len(l)):
    if l[i]<s:
        s=l[i]
print(s)

# 3.  Write a program to find the second largest element in a list.(here duplicates are allowed)

l=list(map(int,input().split()))
h1=float("-inf")
h2=h1
for i in range(len(l)):
    if l[i]>h1:
        h2=h1
        h1=l[i]
    elif l[i]>h2:
        h2=l[i]
print(h2)

# 4. Write a program to find the second largest number in a list.

l=list(map(int,input().split()))
h1=float("-inf")
h2=h1
for i in range(len(l)):
    if l[i]>h1:
        h2=h1
        h1=l[i]
    elif l[i]>h2 and l[i]<h1:
        h2=l[i]
print(h2)

# 5. Write a program to find the second smallest number in a list.

l=list(map(int,input().split()))
s1=float("inf")
s2=s1
for i in range(len(l)):
    if l[i]<s1:
        s2=s1
        s1=l[i]
    elif l[i]<s2 and l[i]>s1:
        s2=l[i]
print(s2)

# 6. Write a program to find the second smallest element in a list.(here duplicates are allowed)

l=list(map(int,input().split()))
s1=float("inf")
s2=s1
for i in range(len(l)):
    if l[i]<s1:
        s2=s1
        s1=l[i]
    elif l[i]<s2:
        s2=l[i]
print(s2)

# 7. Write a program to find the third largest number in a list.

l=list(map(int,input().split()))
h1=float("-inf")
h2=h1
h3=h2
for i in range(len(l)):
    if l[i]>h1:
        h3=h2
        h2=h1
        h1=l[i]
    elif l[i]>h2 and l[i]<h1:
        h3=h2
        h2=l[i]
    elif l[i]>h3 and l[i]<h2:
        h3=l[i]
print(h3)

# 8. write a program to find the third smallest number in a list.

l=list(map(int,input().split()))
s1=float("inf")
s2=s1
s3=s2
for i in range(len(l)):
    if l[i]<s1:
        s3=s2
        s2=s1
        s1=l[i]
    elif l[i]<s2 and l[i]>s1:
        s3=s2
        s2=l[i]
    elif l[i]<s3 and l[i]>s2:
        s3=l[i]
print(s3)

# 9.Write a program to sort a list without using any built in sorting functions.

l=list(map(int,input().split()))
for i in range(len(l)):
    for j in range(i+1,len(l)):
        if l[i]>l[j]:
            l[i],l[j]=l[j],l[i]
print(*l)

# 10. Write a program to find the Nth largest element in alist.

l=list(map(int,input().split()))
k=int(input())
for i in range(len(l)):
    for j in range(i+1,len(l)):
        if l[i]>l[j]:
            l[i],l[j]=l[j],l[i]
print(l[len(l)-k])

# 11. Write a program to print the first four smallest missing elements from a list.

l=list(map(int,input().split()))
k=min(l)+1
c=0
while True:
    if k not in l:
        print(k)
        c+=1
        if c==4:
            break
    k+=1