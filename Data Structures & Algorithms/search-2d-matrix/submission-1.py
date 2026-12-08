class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        in_list = []

        for row in matrix :

            if row[0] <= target <= row[len(row) - 1] :
                in_list = row
                break
        
        if in_list :
            l,r = 0, len(in_list) - 1
            while l <= r :
                m = (l+r) // 2 
                if in_list[m] > target :
                    r = m - 1
                elif in_list[m] < target:
                    l = m + 1
                else : 
                    return True
            return False
        else :
            return False
        