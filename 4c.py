n=int(input('enter a positive no=' ))
sum=0
for i in range(0,n+1):
    if i%3==0:
        continue
    if i%5==0:
        pass
    else:
        sum+=i
        if sum>50:
            break
        print(i)
    
