def birthday(s, d, m):
    l=len(s)
    waysCut = 0
    
    for i in range(l) :
        sum = 0
        k=i
        for k in s[i:i+m]:
            sum=sum+k
        if sum == d:
            waysCut+=1
    return waysCut


birthday([2 ,5 ,1 ,3, 4, 4 ,3 ,5 ,1 ,1, 2 ,1 ,4 ,1 ,3 ,3 ,4 ,2,1 ],18,7)
