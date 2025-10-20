def staircase(n):
    while n <= 0 or n > 100:
        staircase(n)

    for i in range(1, n + 1):
        print(" " * (n - i) + "#" * i)



staircase(5)

    
        

            
