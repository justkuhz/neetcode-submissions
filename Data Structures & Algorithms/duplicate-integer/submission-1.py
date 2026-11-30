"""
Possible clarification questions:
1) Is nums an integer array?
2) What is the range of elements in nums?
3) How long is nums? Can nums be empty?

Approach:
I think we can use a hash set to keep track of elements we have already seen, and at any point  if we are reading an element in nums and it is already present in the set then we can return True.
If we run out of elements in nums then we would return False.

O(n) time as we need to read every element in nums and O(n) space in the case we store every num and there are no duplicates.
"""
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        
        return False