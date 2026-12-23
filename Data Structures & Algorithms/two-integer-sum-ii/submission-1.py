class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l, r = 0, 1
        res = [0, 1]
        _sum = numbers[l] + numbers[r]
        max_sum = _sum
        while r < len(numbers) and l < r and _sum < target:
            r += 1
            if not (r < len(numbers)):
                break
            _sum += numbers[r]
            if not (_sum > target):
                max_sum = _sum
                res = [l, r]
            else:
                # while l < r and _sum > target:
                #     l += 1
                #     _sum -= numbers[l]
                res = [l, r]
                break

        res[0] += 1
        res[1] += 1
        return res
                