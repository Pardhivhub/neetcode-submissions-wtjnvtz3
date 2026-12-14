class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t:
            return ""

        left = 0
        count_2 = {}
        best_start = 0
        best_length = len(s) + 1

        for char in t:
            count_2[char] = count_2.get(char, 0) + 1

        count_1 = {}
        matched = 0

        for right in range(len(s)):
            char = s[right]
            count_1[char] = count_1.get(char, 0) + 1

            if char in count_2 and count_1[char] == count_2[char]:
                matched += 1

            while matched == len(count_2):
                length = right - left + 1
                if length < best_length:
                    best_start = left
                    best_length = length

                char = s[left]
                if char in count_2 and count_1[char] == count_2[char]:
                    matched -= 1
                count_1[char] -= 1
                left += 1

        if best_length > len(s):
            return ""
        return s[best_start:best_start + best_length]