class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        def check(s):
            if matrix[s][0] > target:
                return -1

            if matrix[s][-1] < target:
                return 1

            return 0
        
        left = 0
        right = len(matrix) - 1

        while left <= right:
            s = (left + right) // 2

            if check(s) == 0: #number is in range
                left_s , right_s = 0 , len(matrix[s])

                while left_s <= right_s:
                    num_s = (left_s + right_s) // 2
                    if matrix[s][num_s] < target:
                        left_s = num_s + 1
                    elif matrix[s][num_s] > target:
                        right_s = num_s - 1
                    else:
                        return True
                return False

            elif check(s) > 0: #number is greater than range
                left = s + 1

            else: #number is less than current range
                right = s - 1
        return False
        
        


            
        