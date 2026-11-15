q=int(input())
s=input()
t=input()
j_s=[]
for i in range(len(s)-len(t)+1):
    if s[i:i+len(t)]==t:
        j_s.append(i)

for _ in range(q):
    l,r=map(int,input().split())
    #l以上r以下の最小のj_sの要素を探す
    left=0
    right=len(j_s)-1
    while left<=right:
        mid=(left+right)//2
        if j_s[mid]<l-1:
            left=mid+1
        else:
            right=mid-1
    if left<len(j_s) and j_s[left]<=r-len(t):
        print("Yes")
    else:
        print("No")