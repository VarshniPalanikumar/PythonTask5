from functools import reduce

num =[1,2,3,4,5,6]
product = reduce(lambda x,y:x*y,num)
print("product of all numbers in the given list is",product)