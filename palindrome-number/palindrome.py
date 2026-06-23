class Solution:
    def isPalindrome(self, x: int) -> bool:
        x_str = str(x)
        x_reversed = x_str[::-1]

        if x_str == x_reversed:
            return True
        else:
            return False