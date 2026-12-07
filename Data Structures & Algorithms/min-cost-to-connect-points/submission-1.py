class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        dist = [float("inf")] * n   # cheapest known edge from the tree to point i
        visited = [False] * n
        dist[0] = 0                 # start the tree at point 0 (any point works)
        res = 0

        for _ in range(n):
            # 1. Pick the unvisited point closest to the tree
            u = -1
            for i in range(n):
                if not visited[i] and (u == -1 or dist[i] < dist[u]):
                    u = i

            visited[u] = True
            res += dist[u]

            # 2. u is now in the tree, so update the other points' best edge
            x1, y1 = points[u]
            for v in range(n):
                if not visited[v]:
                    d = abs(x1 - points[v][0]) + abs(y1 - points[v][1])
                    if d < dist[v]:
                        dist[v] = d

        return res