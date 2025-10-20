def divisibleSumPairs(n, k, ar):
    count = 0
    i = 0
    while i < n - 1:
        for j in range(i + 1, n):
            s = ar[i] + ar[j]
            if s % k == 0 :
                count += 1
        i += 1
    return count