def sum_multiples(n):
    i = 1
    sum=0
    while i < n:
        if i %3==0 or i%5==0:
            sum+=i
        i+=1
    return sum

def count_vowels(s):
    v_word =["a", "e", "i", "o", "u"]
    i=0
    count = 0
    for i in range(len(s)):
        if s[i] in v_word:
            count +=1
    return count

def find_max(n):
    l=len(n)
    i=0
    max_n=n[0]
    for i in range(l):
        if n[i] > max_n:
            max_n=n[i]
    return max_n

