class Solution:
    def climb(n):
        if n <= 2:
            return 1

        return climb(n - 1) + climb(n - 2)
    
    print(climb(4))