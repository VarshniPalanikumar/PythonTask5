my_str = "abc12345"

var= [(lambda x:x)(x) for x in my_str if x.isdigit()]
print(var)
is_number = lambda s: s.isdigit()
print(is_number(my_str))
