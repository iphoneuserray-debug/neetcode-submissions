class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        def searchRow(i, j):
            mid = i + (j - i) // 2
            if i >= j:
                return i
            if i == mid:
                if target >= matrix[j][0]:
                    return j
                else:
                    return i
            if matrix[mid][0] > target:
                return searchRow(i, mid - 1)
            elif matrix[mid][0] <= target:
                return searchRow(mid, j)
        

        def searchCell(l, r, row):
            if l > r:
                return False
            
            mid = l + (r - l) // 2

            if matrix[row][mid] > target:
                return searchCell(l, mid - 1, row)
            elif matrix[row][mid] < target:
                return searchCell(mid + 1, r, row)
            else:
                return True
        row = searchRow(0, len(matrix) - 1)
        print(row)
        return searchCell(0, len(matrix[row])- 1, row)