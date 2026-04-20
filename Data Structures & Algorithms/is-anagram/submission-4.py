class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        """
        hashmap approch
        step 1 
            check of they are the same length first     
                if not -> return false 
        step 2 
            create a count dictionary 
            run a traversal on one of them 
                add the s character of s into the dictronary 
                then subtract the value if seen in t 
        step 3
            check if the value is not equle to 0 
                then return false 
            if so all the way then return true                 

        """
        # O(n)
        # space O(n)-> becasue of the dict
        if len(s) != len(t):
            return False 
        
        count = {}

        for i in s:
            count[i] = count.get(i,0) +1 
        for i in t:
            count[i] = count.get(i,0) - 1 
        for val in count.values():
            if val != 0:
                return False 
        return True

