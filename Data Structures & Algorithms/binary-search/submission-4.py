class Solution:
    def search(self, nums: List[int], target: int) -> int:

        s,e = 0, len(nums) -1

        while s <= e :

            middle = (s + e) // 2
            
            if nums[middle] != target :

                if nums[middle] > target  : 
                    e = middle - 1 
                elif nums[middle] < target:
                    s = middle + 1
            else : 
                return middle

        return -1 

