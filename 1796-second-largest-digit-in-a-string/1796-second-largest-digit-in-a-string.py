class Solution:
    def secondHighest(self, s: str) -> int:
        first = -1
        second = -1

        for ch in s:
            digit = 0

            if ch in "0123456789":
                digit = int(ch)

                if digit > first:
                    second = first
                    first = digit
                elif first > digit > second:
                    second = digit

        return second 