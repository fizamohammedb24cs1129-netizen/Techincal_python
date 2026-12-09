class Solution(object):
    def jump(self, nums):
        jump=0
        current=0
        farthest=0
        for i in range(len(nums)-1):
            farthest=max(farthest,i+nums[i])
            if i==current:
                jump+=1
                current=farthest
        return jump
    nums=[2,3,1,1,0,4]
    print(jump(nums))