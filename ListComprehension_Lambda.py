num =[1,2,3,4,5,6]
squares = list((lambda x:x*x)(x) for x in num if x % 2 == 0)
print(squares)