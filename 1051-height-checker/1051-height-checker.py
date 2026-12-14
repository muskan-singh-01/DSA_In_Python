class Solution:
    def heightChecker(self, heights):

        expected = heights[:]
        n = len(expected)

        # Bubble Sort
        for i in range(n):
            for j in range(n - 1 - i):

                if expected[j] > expected[j + 1]:
                    expected[j], expected[j + 1] = expected[j + 1], expected[j]

        # Compare arrays
        count = 0

        for i in range(n):
            if heights[i] != expected[i]:
                count += 1

        return count