from string import ascii_letters, digits


class Solution:
    def isPalindrome(self, s: str) -> bool:
        alphanumeric = set(ascii_letters + digits)
        raw_string = ''.join(s.lower().split())
        for char in raw_string:
            if char not in alphanumeric:
                raw_string = raw_string.replace(char, '')
        left, right = 0, len(raw_string) - 1
        while left < right:
            if raw_string[left] != raw_string[right]:
                return False
            left += 1
            right -= 1
        return True
