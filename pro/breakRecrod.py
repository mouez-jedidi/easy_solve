def breakingRecords(scores):
    best = worst = scores[0]
    bb = bw = 0 
    for s in scores[1:]:
        if s > best :
            best = s 
            bb +=1
        elif s < worst:
            worst = s 
            bw +=1
    return [bb,bw]
breakingRecords([3,4, 21 ,36, 10, 28, 35, 5 ,24 ,42])
            

