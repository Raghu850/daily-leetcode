import heapq
from typing import List

class Solution:
    def maxTotalValue(self, nums: List[int], k: int) -> int:
        n = len(nums)
        mx = [nums]
        mn = [nums]
        j = 1
        while (1 << j) <= n:
            h = 1 << (j - 1)
            pm, pn = mx[-1], mn[-1]
            mx.append(list(map(max, pm[:-h], pm[h:])))
            mn.append(list(map(min, pn[:-h], pn[h:])))
            j += 1

        def val(l, r):
            t = (r - l + 1).bit_length() - 1
            a, b = mx[t], mn[t]
            s = r - (1 << t) + 1
            return max(a[l], a[s]) - min(b[l], b[s])

        heap = [(-val(l, n - 1), l, n - 1) for l in range(n)]
        heapq.heapify(heap)
        total = 0
        for _ in range(k):
            v, l, r = heapq.heappop(heap)
            total -= v
            if r > l:
                heapq.heappush(heap, (-val(l, r - 1), l, r - 1))
        return total