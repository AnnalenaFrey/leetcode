class Solution:
    def romanToInt(self, s: str) -> int:

        roman_to_int_dict = {
            "I" : 1,
            "V" : 5,
            "X" : 10,
            "L" : 50,
            "C" : 100,
            "D" : 500,
            "M" : 1000
            }

        result = 0

        for i in range(len(s)-1):
            if roman_to_int_dict[s[i]] < roman_to_int_dict[s[i+1]]:
                current = roman_to_int_dict[s[i]]
                result -= current
            else:
                current = roman_to_int_dict[s[i]]
                result += current

        result += roman_to_int_dict[s[-1]]

        return result