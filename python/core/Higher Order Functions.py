 #1.  Use map() with a lambda to add 5 to every element of the following nested list [[1, 2], [3, 4], [5, 6]]

'''l=[[1,2],[3,4],[5,6]]
l1=list(map(lambda x:x+[5],l))
print(l1)'''


# 2.  Given a dictionary: d = {"apple": 100, "banana": 40, "cherry": 150} . Use filter() to keep only the keys whose values are greater than 50.

'''def fun(a):
    if d[a]>50:
        return True
    return False
d={"apple":100,"banana":40,"cherry":150}
d1=list(filter(fun,d))
for i in d1:
    print(i,d1)

      or  using lambda'''

'''d={"apple":100,"banana":40,"cherry":150}
f=dict(filter(lambda x:x[1]>50,d.items()))
print(f)'''

# 3. Use functools.reduce() with a lambda to find the largest number from a given list Dynamically.

'''k=list(map(int, input().split()))
m=-10**6
for i in k:
    m=i
from functools import reduce
print(reduce(lambda x,y: x if x>y else y,k))'''

# 4. What happens if the lambda passed to reduce() accepts only one parameter or three parameters? Explain the output or error'''


'''from functools import reduce
reduce(lambda x: x * 2, [1, 2, 3])'''

# TypeError: <lambda>() takes 1 positional argument but 2 were given

'''reduce(lambda x, y, z: x + y + z, [1, 2, 3])'''

#TypeError: <lambda>() missing 1 required positional argument: 'z'

'''reduce() always passes two arguments to the function:
the accumulated value
the next element from the iterable

But the lambda only accepts one parameter, so Python raises an error.
reduce() only supplies two arguments, but the lambda expects three.
Since the third argument is missing, Python throws an error.'''

#5. Use map() on a string to convert each character into its ASCII value
#(using ord()). Print the result list.

'''text = "Python"
ascii_values = list(map(ord, text))
print(ascii_values)'''


#6.# Use filter() to remove all vowels from a string and print the final string

'''v="AEIOUaeiou"
s=list(filter(lambda x: x not in v,input()))
print(s)'''

# 7.  Use reduce() to concatenate a list of characters into a single string.Example input: ['P', 'y', 't', 'h', 'o', 'n'].


'''from functools import reduce
l=['p','y','t','h','o','n']
def fun(a,b):
    return a+b
s=reduce(fun,l)
print(s)'''

#8. #  Given a list of integers, use map() with id() to print the memory address of each element.
# Example: [10, 350, 10, 350, 20] — explain why some addresses repeat

'''l=[10, 350, 10,350,20]
addresses = list(map(lambda x: id(x), l))
for i in range(len(l)):
    print(f"Value: {l[i]} → Address: {addresses[i]}")


explanation:-
The two 10 values have the same memory address.
The two 350 values may also have the same memory address (depending on Python version and context).
Reason 1: Integers are immutable
In Python, integers are immutable. If the same integer value appears multiple times, Python may reuse the same object in memory instead of creating a new one.
 Reason 2: Integer caching (small integer optimization)
Python automatically caches small integers (typically from -5 to 256).

What about 350?
350 is outside the small integer cache range.
However, in some cases (like when defined in the same code block), Python may still reuse the object.
If created dynamically (e.g., through computation or input), they may have different addresses.'''


#9.Explain the difference between:
# map(str, [1, 2, 3])
# map(lambda x: str(x), [1, 2, 3])
# Which one is faster and why?


'''Key Difference
map(str, ...)	                          map(lambda x: str(x), ...)
Uses built-in function directly	            Uses a wrapper function
One function call	                         Two function calls
Cleaner & more Pythonic	                      Slightly more overhead

✅ map(str, [1,2,3]) is faster.
Because:
str is a built-in function implemented in C.
map() calls it directly.
No extra Python-level function wrapper is created.

In the lambda version:
Python calls the lambda function.
The lambda function calls str().
That means one extra function call per element.
Function calls in Python have overhead.'''

#10.# Given a list of numbers:
# [5, 10, 15, 20, 25, 30]
# Perform the following in a single pipeline:
# Use map() to square each number
# Use filter() to keep only numbers divisible by 5
# Use reduce() to calculate the sum of remaining numbers

'''from functools import reduce
l=[5,10,15,20,25,30]
v=reduce(lambda x,y: x+y,filter(lambda x: x%5 == 0,map(lambda x: x**2,l)))
print(v)'''

#11. Given two lists:
# a = [1, 2, 3, 4] b = [10, 20, 30, 40]
# Use map() with a lambda to create a new list containing the sum of corresponding elements.
# What happens if the lists are of unequal length

'''a = [1, 2, 3, 4]
b = [10, 20, 30, 40]
print(list(map(lambda x,y: x+y,a,b)))'''

#12. Given a list:
#nums = [12, 15, 7, 18, 20, 21, 25]
#Use filter() and lambda to keep numbers that are divisible by 3 OR divisible by 5 but NOT divisible by both.
#Explain how the logical condition works

'''nums=[12,15,7,18,20,21,25]
l=list(filter(lambda x:(x%3==0)^(x%5==0),nums))
print(l)'''

# 13. Given a list:
# nums = [1, 2, 3, 4]
# Use reduce() with a lambda to compute the sum, but start with an initial value of 10.
# Explain how the initial value affects the reduction process.


'''from functools import reduce
nums = [1, 2, 3, 4]
result = reduce(lambda x, y: x + y, nums, 10)
print(result)

explanation:-

When you provide an initial value (here, 10), reduce() starts the accumulation with that value instead of the first element of the list.

Step-by-step execution:

Initial value = 10
10 + 1 = 11
11 + 2 = 13
13 + 3 = 16
16 + 4 = 20
Final result = 20'''


#14.Consider the code below:
# nums = [[1, 2], [3, 4], [5, 6]] result = list(map(lambda x: x.append(10), nums))
#print("Result:", result) print("Nums:", nums)
#Questions
# What will be the output of result?
# What will be the output of nums?
# Why does map() behave this way with list.append()?
# How can you modify the lambda so that nums is not changed

'''nums=[[1,2],[3,4],[5,6]]
result=list(map(lambda x:x.append(10),nums))
print("Result:",result)
print("Nums:",nums)


1.Result: [None, None, None]
2.Nums: [[1, 2, 10], [3, 4, 10], [5, 6, 10]]
3. map() stores whatever the lamda returns.since append() returns none, map() collects none.
4.we must avoid append() and create new list.

correct is:
result=list(map(lambda x:x+[10],nums))
output:
Result: [[1, 2, 10], [3, 4, 10], [5, 6, 10]]
Nums: [[1, 2], [3, 4], [5, 6]]'''


#15.1. Explain the difference between map(), filter(), and reduce() in Python.
#• What does each function return?
# When should you prefer lambda functions over normal functions

 '''map()
🔹 Purpose:
Applies a function to every element in an iterable.

🔹 Syntax:
map(function, iterable)

🔹 What it returns:
A map object (iterator) → usually converted to a list, tuple, etc.

🔹 Example:
nums = [1, 2, 3]
result = list(map(lambda x: x * 2, nums))
# Output: [2, 4, 6]

🔹 When to use:
When you want to transform each element.

2️⃣ filter()

🔹 Purpose:
Selects elements from an iterable based on a condition.

 Syntax:
filter(function, iterable)

🔹 What it returns:
A filter object (iterator) → usually converted to a list.

🔹 Example:
nums = [1, 2, 3, 4]
result = list(filter(lambda x: x % 2 == 0, nums))
# Output: [2, 4]

🔹 When to use:
When you want to keep only elements that satisfy a condition.

✅ 3️⃣ reduce() (from functools)

🔹 Purpose:
Reduces an iterable to a single value by repeatedly applying a function.

🔹 Syntax:
from functools import reduce
reduce(function, iterable[, initializer])

🔹 What it returns:
A single final value (not an iterator).

🔹 Example:
from functools import reduce
nums = [1, 2, 3, 4]
result = reduce(lambda x, y: x + y, nums)
# Output: 10

🔹 When to use:
When you want to combine all elements into one result (sum, product, etc.).


Use lambda functions when:

✔ The function is short and simple
✔ It is used only once
✔ You want concise code inside map(), filter(), or reduce()

Example:

map(lambda x: x * 2, nums)
❌ When to Prefer Normal Functions (def)

Use a normal function when:

✔ The logic is complex or long
✔ The function is reused in multiple places
✔ You need better readability
✔ You want documentation (docstring)

Example:

def square(x):
    return x * x

map(square, nums)'''

