def getTotalX(a, b):
    arr_1=[]
    arr_2=[]
    x = 1
    
    while x <= 100:
        res = all(x % n == 0 for n in a )
        if res == True:
            arr_1.append(x)
        x+=1
    for m in arr_1:
        res = all(s % m == 0 for s in b)
        if res == True :
            arr_2.append(m)
    
    print(arr_2)
getTotalX([2,3],[2,4])