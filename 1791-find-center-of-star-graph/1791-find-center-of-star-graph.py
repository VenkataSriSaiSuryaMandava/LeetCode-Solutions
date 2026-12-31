class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        count = defaultdict(int)

        for src, dst in edges:
            count[src] += 1
            count[dst] += 1
        
        for edge, cnt in count.items():
            if cnt > 1:
                return edge