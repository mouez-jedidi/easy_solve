def timeConversion(s):
    am ="AM"
    pm ="PM"
    h = s[0:2]
    if am in s :
        if h == "12":
            mil = "00"+s[2:8]
        else : 
            mil = s[0:8]
    if pm in s:
            if h == "12":
                mil =   s[0:8]
            else : 
                 sum = int(h) + 12 
                 mil = str(sum)+s[2:8]
    return mil 
res = timeConversion("02:00:00PM")
print(res)
