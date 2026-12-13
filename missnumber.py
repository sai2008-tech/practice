n=int(input())
a=[int(x) for x in input().split()]
sum=0
p=int((n*(n+1))/2)
for i in range(n-1):
    sum+=a[i]
miss=p-sum
print(miss)
