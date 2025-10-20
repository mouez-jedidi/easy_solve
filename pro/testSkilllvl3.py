def secondLarge(arr):
    temp = 0
    l=len(arr)
    i=0
    for i in range(l-1):
        for j in range(i+1,l):
            if arr[j]<arr[i]:
                temp = arr[j]
                arr[j]=arr[i]
                arr[i] = temp
    maxValue = arr[-1]
    stack=[]
    for k in reversed(arr):
        if k != maxValue and k not in stack:
            stack.append(k)
    
    second = stack[0]
    print(arr)    
    print(second)
secondLarge([1,0,3,15,15,100])