#normal code 
numbers = [11, 20, 31, 40, 51, 60, 71, 80, 91, 100]
def even(x):
    return x % 2 == 0
evens = list(filter(even, numbers))
print("Even numbers: ", evens)

#using lambda function 
numbers = [11, 20, 31, 40, 51, 60, 71, 80, 91, 100]
even = list(filter(lambda x: x % 2 == 0 and x > 50, numbers))
print("Even numbers greater than 50: ", even)