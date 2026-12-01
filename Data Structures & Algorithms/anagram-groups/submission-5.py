"""
Clarifying questions:
1) how many elements can we have in the array strs?
2) how long can the longest string element be in strs array?
3) Can there be repeats of the same word and how should we handle that?
4) Can array strs be empty?

Approach:
- For each unique anagram, they all have the same "key" if we sort the word
- I'm thinking we can use a hashmap with the sorted anagram as a key and the value being a running list of words that map to that key
- For each word we would sort, check if an existing key exists, and then append or add a new mapping for that word
- We can use a defaultdict for simplification here

Time complexity:
We have to sort each word, which would be O(mlogm) where m is the length of said string
There are a total of n number of words
Therefore time would be O(n*mlogm) where n is number of elements and m is length of string

Space complexity would be O(n) as we would have to store n number of words
"""
from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # init map
        anagrams = defaultdict(list)

        # iterate over all words
        for word in strs:
            # sort the word to get key
            key = "".join(sorted(word))
            anagrams[key].append(word)

        # print out all values from the anagrams map
        return list(anagrams.values())
