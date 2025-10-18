
# Practise deep copy and shallow copy
# write a program to sum all the numbers in this nested list without flattening. use recursion.
# x=[1,2,3,[1,2,3],4,5,6,[3,4,5,[2,3,4,[1,2,3]]]]
# write a program to print fibonacci series using recursion
import copy
original=[1,2,[3,4],5]
shallow=copy.copy(original)
deep=copy.deepcopy(original)
original[2][0]=90
print("Original:", original)
print("Shallow Copy:", shallow)
print("Deep Copy:", deep)

x = [1, 2, 3, [1, 2, 3], 4, 5, 6, [3, 4, 5, [2, 3, 4, [1, 2, 3]]]]

def sum_nested_list(lst):
    total = 0
    for i in lst:
        if isinstance(i, list):        # If element is a list → recursive call
            total += sum_nested_list(i)
        else:
            total += i                 # Add the number directly
    return total

print("Sum of all elements:", sum_nested_list(x))


def fibonacci(n):
    if n <= 1:
        return n
    else:
        return fibonacci(n-1) + fibonacci(n-2)

terms = int(input("Enter number of terms: "))

print("Fibonacci Series:")
for i in range(terms):
    print(fibonacci(i), end=" ")

