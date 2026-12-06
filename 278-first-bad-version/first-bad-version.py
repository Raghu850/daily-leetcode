# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        i = 0
        j = n + 1
        while i + 1 < j:
            mid = (i+j) // 2
            if isBadVersion(mid):
                j = mid
            else:
                i = mid
        return j