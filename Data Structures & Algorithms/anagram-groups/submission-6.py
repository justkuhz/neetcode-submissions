"""
Clarifying questions:
1) how many elements can we have in the array strs?
2) how long can the longest string element be in strs array?
3) Can there be repeats of the same word and how should we handle that?
4) Can array strs be empty?
5) Are there any restrictions to what can be in each string element?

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

Can we solve this without sorting and instead using O(n*m) time? 
--- Note: This only works because we are limiting the characters that can be present in the string to lowercase english characters, becomes way more complicated if we have upper case and numbers and symbols
- We can create a key for each word using one passthrough by counting the number of each characters in a 26-size array tracking each lowercase english char
- We can then use this key to group each word into a anagram grouping
"""
from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # init anagrams map
        anagrams = defaultdict(list)

        # iterate over strings
        for string in strs:
            # build char freq map
            count = [0] * 26

            # iterate over chars in string
            for char in string:
                count[ord(char) - ord('a')] += 1

            # append into map
            anagrams[tuple(count)].append(string)
        
        # return all of our list-values as a list
        return list(anagrams.values())