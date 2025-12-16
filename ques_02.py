def freq_finder(str):
    words=str.split()  #splited the string into list of each word
    res={}  #resultant dictionary
    for w in words:
        if w in res:res[w]+=1
        else:res[w]=1   # storing a new key-val pair in dictionary
    return res

result=freq_finder("Temp is low AQI is high exams are over bye bye")
print(result)