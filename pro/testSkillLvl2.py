def pairDivisbleByK(ar,k):
    n=len(ar)
    count = 0
    i = 0
    while i < n - 1:
        for j in range(i + 1, n):
            s = ar[i] + ar[j]
            if s % k == 0 :
                count += 1
        i += 1
    return count

def compression(s):
    i=0
    l=len(s)
    compressedString=""
    while i < l:
        count = 0
        j=i
        compressedString+=s[i]
        while j < l:
            if s[i] == s[j]:
                count +=1
                j=j+1
            else:
                break            
        compressedString+=f"{count}"
        i=j     
    return compressedString

def balanced(s):
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}
    
    for char in s:
        if char in "([{":
            stack.append(char)
        elif char in ")]}":
            if not stack or stack[-1] != pairs[char]:
                return "not balanced"
            stack.pop()
    
    return "balanced" if not stack else "not balanced"

res = balanced("(asd(a))")
print(res)


       


