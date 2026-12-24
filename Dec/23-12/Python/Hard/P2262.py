class Solution:
    def appealSum(self, s):
        last_seen = {}
        total_appeal = 0
        current_appeal = 0

        for i, char in enumerate(s):
            # If char hasn't been seen yet, default to -1
            prev_index = last_seen.get(char, -1)
            last_seen[char] = i

            # Add the gain from new substrings ending at index i
            current_appeal += i - prev_index
            total_appeal += current_appeal

        return total_appeal
