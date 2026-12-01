"""
Clarifying questions:
1) Can integer array nums have 0 or 1 elements and how should we handle?
2) Can integer array have negative numbers?
3) How long can integer arrays be?

Intuition:
- I think we can use a hashmap since we want to track both indexes and the values of elements in the array nums. 
- Our hashmap should use the value as a key and index as a value so we can quickly check if an element exists in the map
- We are required to track indexes as we are returning the indexes for the two elements that sum to target.
- We can iterate over nums using a for loop and exit once we have an acceptable pair

O(n) time, read once over every element worst case
O(n) space, hold every element worst case
"""

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # init hashmap
        seen = {}

        # iterate over nums array
        for i in range(len(nums)):
            # check if valid complement in hashmap
            complement = target - nums[i]
            if complement in seen:
                return [seen[complement], i]
            
            # insert curr index/value pair into seen map
            seen[nums[i]] = i

        