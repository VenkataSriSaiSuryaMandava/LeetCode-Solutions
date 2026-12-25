class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        n = min(n, 3)
        states = set()

        for mask in range(16):
            count = mask.bit_count()

            if count > presses:
                continue

            if (presses - count) % 2 != 0:
                continue

            bulbs = []

            for j in range(1, n + 1):
                state = 1

                if mask & 1:
                    state ^= 1

                if mask & 2 and j % 2 == 0:
                    state ^= 1

                if mask & 4 and j % 2 == 1:
                    state ^= 1

                if mask & 8 and j % 3 == 1:
                    state ^= 1

                bulbs.append(state)

            states.add(tuple(bulbs))

        return len(states)