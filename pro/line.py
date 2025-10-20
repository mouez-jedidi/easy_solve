def alternatingCharacters(s):
    first_line = s.splitlines()[0]
    q = int(first_line)
    l = len(s)
    k=0
    count = 0
    deletion = [q-1]
    while q < 1 or q > 10 or l < 1 or l > pow(10,5):
        alternatingCharacters(s)
    for i in range(q):
        new_word = ""
        mot = s.splitlines()[i+1]
        motl = len(mot)
        print("this is lenght",motl)
        while k < motl - 1 :
            if mot[k] == mot[k+1]:
                count = count +1
                k=k+1
            else:
                new_word += mot
                k=k+1
        deletion.append(count)
    for row in deletion:
        print(row)
            




s="""3
AAAAA
ABABAB
ABBBBB"""

alternatingCharacters(s)