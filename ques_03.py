def rotation(l,k,rotate):
    n=len(l)
    if(rotate=="right"):   # if rotation is of right side
        for i in range(k):  # how many times we will rotate
            last=l[n-1]   #store last elm in a var then store in first
            for j in range(n-1,0,-1):  # rotating each elm by one one step
                l[i]=l[i-1]
            l[0]=last
    elif (rotate=='left'):   # if rotation is of left side
        for i in range(k):
            first=l[0]    #store first elm in a var then put it in last 
            for j in range(0,n-1,1):
                l[j]=l[j+1]
            l[n-1]=first
    return l
lst = [10,2,90,-2,13]
k = 2
print("Given list is :-",lst)
print("Output resutl:-",rotation(lst, k, "right"))
