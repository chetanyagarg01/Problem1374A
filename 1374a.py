t=int(input())
for i in range(t): 
    x,y,n=map(int,input().split())
    m = (n-y)//x
    print ((m*x)+y)


