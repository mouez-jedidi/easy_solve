arr = [1,2,0,0,-1]
def plusMinus(arr):
    n = len(arr)
    moin = 0
    plus = 0
    zero = 0
    i = 0
    while n == 0 or n > 100:
        plusMinus(arr)
    for i in range(n) :
        if arr[i] < -100 or arr[i] > 100:
            plusMinus(arr)
        if arr[i] >0:
            plus = plus + 1
        elif arr[i] == 0 :
            zero = zero +1
        else :
            moin = moin +1
    ratio_zero = zero / n
    ratio_plus = plus / n
    ratio_minus = moin / n
    return ratio_minus , ratio_plus , ratio_zero

plusMinus(arr)
