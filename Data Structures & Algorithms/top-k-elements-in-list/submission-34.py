class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = defaultdict(int)
        for n in nums:
            count[n] += 1
        
        buckets = [[] for i in range(len(nums) + 1)]

        for n, freq in count.items():
            buckets[freq].append(n)
        
        res = []

        for i in range(len(buckets)-1, 0, -1):
            for n in buckets[i]:
                res.append(n)
            
            if len(res) == k:
                return res