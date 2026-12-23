class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        max_length = 0
        max_frequency = 0
        count = {}
        res = 0

        for r in range(len(s)):
            count[s[r]] = count.get(s[r], 0) + 1

            while (r-l+1) - max(count.values()) > k:
                count[s[l]]-=1
                l+=1

            res = max(res, r - l + 1)
        return res
            # window_length = right - left + 1

            # if window_length - max_frequency > k:
            #     count[s[left]] -= 1
            #     left += 1

            # max_length = max(max_length, right - left + 1)

        #return max_length