class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l, r = 0, 1
        _sum = numbers[l] + numbers[r]
        while r < len(numbers) and l < r and _sum != target:
            r += 1
            _sum += numbers[r]
            if _sum == target:
                break
            elif _sum < target:
                continue
            elif _sum > target:
                while l < r and _sum > target:
                    l += 1
                    _sum -= numbers[l]

        return [l + 1, r + 1]
                