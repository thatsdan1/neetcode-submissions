class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """
        steps: 
            create a dict (the diffrences, the value)
            then run through a traversal of the nums 
                make a diffrences var = target-nums 
                then run through the traversal to see if we see the diffrences 
                in the map
                    return the number index and what we have
                add the number and its index
            if not return a empty list
        Input: 
        nums = [3,4,5,6], target = 7
        Output: [0,1]

        diffrence => {4:3}
        1. 
            7-3= 4
        if diffrence is in seen: 
            yes 
            return []

        """
        seen = {}

        for num in range(len(nums)):
            diffrence = target - nums[num]
            if diffrence in seen:
                return [seen[diffrence],num]
            seen[nums[num]] = num
        return []
        