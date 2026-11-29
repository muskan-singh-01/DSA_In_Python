
class Solution:
    def findAnagrams(self, s, p):

        if len(p) > len(s):
            return []

        ans = []

        p_count = [0] * 26
        window_count = [0] * 26

        # Build frequency of p and first window
        for i in range(len(p)):
            p_count[ord(p[i]) - ord('a')] += 1
            window_count[ord(s[i]) - ord('a')] += 1

        # Check first window
        if p_count == window_count:
            ans.append(0)

        # Slide the window
        for right in range(len(p), len(s)):

            # Add new character
            new_char = s[right]
            window_count[ord(new_char) - ord('a')] += 1

            # Remove old character
            left_char = s[right - len(p)]
            window_count[ord(left_char) - ord('a')] -= 1

            # Compare frequencies
            if p_count == window_count:
                ans.append(right - len(p) + 1)

        return ans
