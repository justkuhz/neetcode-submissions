"""
Clarifying questions:
1) What is the range of numbers that can be in array nums?
2) Can array nums be empty or have less elements than k?

Thoughts on initial approach:
- We can one pass this by sorting or using a heap but that for O(nlogn) time, but that seems really simple which makes me want to try and find an O(n) time approach
- Since the array is limited to being 10000 elements at most, this is a reasonable amount for us to build a frequency array where we count the number of times each number shows up
- Then we can count backwards to append answers until our resulting list == k
- We can use a hashmap to keep track of how many times we see each number

O(n) time complexity as we basically iterate over the array once and then the freq array of max 10,000 once (constant so we ignore)
O(n) space complexity as we keep track of n elements in freq array
"""
from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # init hashmap and freq map
        seen = defaultdict(int)
        # a number can only appear as many times as the length of elements
        freq = [[] for i in range(len(nums) + 1)]

        # iterate over nums
        for num in nums:
            seen[num] += 1
        
        # iterate over hashmap and fill in freq map
        for num, count in seen.items():
            freq[count].append(num) 

        # start from highest counts and fill up res list
        res = []
        for i in range(len(freq) - 1, -1, -1):
            # iterate over list of answers in bucket
            for num in freq[i]:
                res.append(num)
                # check for k
                if len(res) == k:
                    return res
        