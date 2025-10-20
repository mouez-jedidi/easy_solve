def kangaroo(x1, v1, x2, v2):
    if v1 == v2:
        return "YES" if x1 == x2 else "NO"
    n = (x2-x1)/(v1-v2)
    if n.is_integer() and n >= 0:
        return "YES"
    else:
        return "NO"
a=kangaroo(2,1,1,2)
print(a)