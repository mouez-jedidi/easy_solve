def countApplesAndOranges(s, t, a, b, apples, oranges):
    appleLandes = []
    orangeLandes = []
    la = len(apples)
    lo = len(oranges)
    count_apples = 0 
    count_orange =  0
    for i in range(la):
        k = apples[i] + a 
        appleLandes.append(k)
    for i in range(lo):
        n = oranges[i] + b 
        orangeLandes.append(n)
    for i in range(la):
        if appleLandes[i] >= s and appleLandes[i] <= t:
            count_apples += 1

    for i in range(lo):
        if orangeLandes[i] >= s and orangeLandes[i] <= t:
            count_orange += 1
   
    print(count_apples,count_orange)

countApplesAndOranges(7,10,4,12,[2,3,-4],[3,-2,-4])