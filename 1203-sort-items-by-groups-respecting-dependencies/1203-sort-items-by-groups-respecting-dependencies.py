class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        itemGraph = [[] for _ in range(n)]
        groupGraph = [[] for _ in range(m)]
        itemIndegree = [0] * n
        groupIndegree = [0] * m

        for i in range(n):
            for j in beforeItems[i]:
                itemGraph[j].append(i)
                itemIndegree[i] += 1

                if group[j] != group[i]:
                    groupGraph[group[j]].append(group[i])
                    groupIndegree[group[i]] += 1

        def topoSort(graph, indegree):
            q = deque(i for i in range(len(indegree)) if indegree[i] == 0)
            order = []

            while q:
                node = q.popleft()
                order.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1

                    if indegree[nei] == 0:
                        q.append(nei)

            return order if len(order) == len(indegree) else []

        itemOrder = topoSort(itemGraph, itemIndegree)
        groupOrder = topoSort(groupGraph, groupIndegree)

        if not itemOrder or not groupOrder:
            return []

        groupedItems = defaultdict(list)

        for item in itemOrder:
            groupedItems[group[item]].append(item)

        result = []

        for g in groupOrder:
            result.extend(groupedItems[g])

        return result