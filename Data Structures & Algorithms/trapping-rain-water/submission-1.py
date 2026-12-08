class Solution:
    def trap(self, height: List[int]) -> int:
        left=0
        right=len(height)-1
        left_max=0
        right_max=0
        water=0
        while right>left:
            left_max=max(height[left],left_max)
            right_max=max(height[right],right_max)
            if right_max>=left_max:
                water+=left_max-height[left]
                left+=1
            else:
                water+=right_max-height[right]
                right-=1
        return water

        

        

        

        