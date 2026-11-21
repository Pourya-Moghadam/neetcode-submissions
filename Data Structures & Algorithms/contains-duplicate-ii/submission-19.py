class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        cache = {}

        for idx, n in enumerate(nums):
            if n in cache and idx - cache[n] <= k:
                    return True
            else:
                cache[n] = idx
        
        return False