class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        longest = 0
        substr = []
        for i in range(len(s)):
            if s[i] in substr:
                longest = max(longest, len(substr))
                index = substr.index(s[i])
                substr = substr[index + 1:]
                substr.append(s[i])
            else:
                substr.append(s[i])
                longest = max(longest, len(substr))
        
        return longest
