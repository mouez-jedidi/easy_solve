def miniMaxSum(arr):
    
    minS = 0 
    maxS = 0
    sum = 0
    
    n = len(arr)
    allS = []
    j = 0
    while j < n:
        for i in range(n):
            if i == j :
                continue
            else:
                sum = sum+arr[i]
        allS.append(sum)
        sum = 0
        j = j + 1
    
    minS = min(allS)
    maxS = max(allS)
    print(minS ,"  " ,maxS)
arr = [1,2,3,4,5]

miniMaxSum(arr)