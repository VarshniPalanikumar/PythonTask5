data1 = {"name":"Arav","age":22}
data2 = {"name":"Priya","age":15}
data3 = {"name":"Guru","age":34}
data4 = {"name":"Raj","age":43}
data5 = {"name":"veni","age":13}
data6 = {"name":"Prabhu","age":19}
people =[data1,data2,data3,data4,data5,data6]

filtered = list(map(lambda x: x if x["age"] >= 18 else None, people))
filtered=list(filter(None, filtered))


print(filtered)



