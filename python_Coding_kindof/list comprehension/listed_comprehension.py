#normal basic code 
cubes = []
for x in range(10):
  if x % 2 == 0:
    cubes.append(x ** 3)
print("using for loop:", cubes)

#using list comprehension
easy = [x ** 3 for x in range(10) if x % 2 == 0]
print("using list comprehension:", even)
