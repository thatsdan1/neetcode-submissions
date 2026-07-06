class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """
        steps
         (bucket sort algo)
         create a bucket dict

         run through the array to full the bucket in
             and fill in to create the buckets

         reate an array
         then run another traversal starting from the back of the buckt map
             # then go through the freq with that indeix
                 # add it to the anser list
                 # then check if the len of the anser list matches k
        """
        buckets = {}
        freq = [[] for i in range(len(nums) + 1)]

        for num in nums:
            buckets[num] = 1 + buckets.get(num, 0)
        for i, cnt in buckets.items():
            freq[cnt].append(i)

        ans = []
        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                ans.append(num)
            if len(ans) == k:
                return ans
        return []
