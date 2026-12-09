class Solution:
    def maxArea(height):
        left=0
        right=len(height-1)
        maxArea=0
        while left<right:
            width=right-left
            heights=min(height[left],height[right])
            area=width*heights
            maxArea=maxArea(maxArea,area)
            if height[left]>height[right]:
                left+=1
            else:
                right-=1
        return maxArea
    height=[1,8,6,2,5,4,83]
    print(maxArea(height))