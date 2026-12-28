class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        leftP = 0
        rows = len(matrix)
        columns = len(matrix[0])
        rightP = (rows * columns) - 1
        while leftP <= rightP:
            middle = (leftP + rightP) // 2
            midRow = (middle // columns)
            midColumn = (middle % columns) 
            if target == matrix[midRow][midColumn]:
                print(str(middle), str(midRow), str(midColumn))
                return True
            elif target > matrix[midRow][midColumn]: 
                leftP = middle + 1
            elif target < matrix[midRow][midColumn]:
                rightP = middle - 1
        print(str(middle), str(midRow), str(midColumn))
        return False