"""
Possible Clarifications:
1) Can strings s and t be empty? If yes, how would we handle if they are both empty?
2) How long can the strings be?
3) What kind of characters make up the strings? lower and upper case? numeric / ascii?

Approach:
1) Quick exit: if length of string s is different than length of string t
2) We can use two approaches here, a slightly more optimal way is to use buckets to sort character frequencies, or we can use a dictionary to also track character frequencies
3) Cleanest way is to use a Counter() obj and compare them

O(m + n) time as counter reads over every char in each string where m is string s length and n is string t length
O(m + n) space as well since we store all chars from both strings
"""
from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        char_s = Counter(s)
        char_t = Counter(t)

        return char_s == char_t
        