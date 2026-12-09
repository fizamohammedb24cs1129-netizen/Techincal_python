nums = [5,7,7,8,8,10]
target = 8
index=[-1,-1]
res=[]
low=0
high=len(nums)
while low<high:
  mid=low+high//2
  if(nums[mid]==target):
    res.append(mid)
  elif(mid>target):
    low=mid+1
  else:
    high=mid-1
if(len(res)!=0):
    print(res)
else:
  print(index)

        