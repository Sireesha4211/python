# 1. Write a program to create a list by taking input from the user and print the list.

l=list(map(int,input().split()))
print(l)

# 2. Write a program to insert an element at a specific index in a list.

l=[1,2,3,4,5,6]
l.insert(3,9)
print(l)

# 3. Write a program to merge two lists into a single list.

l=[3,4,5,6,7]
l1=[5,7,8,3,2,7]
l2=l+l1
print(l2)

# 4.  Write a program to remove a specific element from a list.

l=[2,4,6,8,4,9]
l.remove(8)
print(l)


# 5.  Write a program to remove an element from a list using its index.

l=[4,6,7,8,9]
l.pop(2)
print(l)

# 6. Write a program to find the index of a given element in a list.

l=[1,2,3,4,5,6,7,8,9]
n=int(input("enter the number"))
print(l.index(n))

# 7. Write a program to count the number of occurrences of an element in a list.

l=[3,6,7,5,2,8,9,7]
n=int(input())
print(l.count(n))

# 8. Write a program to find the sum of the first and last elements of a list.

l=[2,5,4,6,8,7,9]
l1=l[0]+l[-1]
print(l1)

# 9. Write a program to calculate the sum of list elements up to a given index.

l=[1,2,3,4,5]
total=0
for i in range(0,len(l)):
    total+=l[i]
print(total)
       #vs

l=[1,2,3,4,5]
index=int(input("enter index"))
total=0
for i in range(index+1):
    total+=l[i]
print(total)

# 10. Write a program to calculate the average of odd numbers in a list.

l=[1,2,3,4,5,6,7,8,9]
odd=[]
for i in l:
    if i%2==1:
        odd.append(i)
avg=sum(odd)/len(odd)
print(avg)

# 11. Write a program to print all prime numbers present in a list.




# 12. Write a program to print the next prime number for each element in the list




# 13. Write a program to print the list in reverse order.

l=[3,5,6,7,8,9]
l.reverse()
print(l)

# 14. Write a program to find sum of any two elements which is equal to key value.

