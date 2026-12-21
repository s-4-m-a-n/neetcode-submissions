class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        N = len(points)
        adj = defaultdict(list)
        for i in range(N):
            x1, y1 = points[i]
            for j in range(i+1, N):
                x2, y2 = points[j]
                dist = abs(x1-x2) + abs(y1-y2)

                adj[i].append((dist, j))
                adj[j].append((dist, i))
        
        total_cost = 0
        visit = set()
        min_heap = [[0, 0]] # (cost, point)

        while len(visit) < N:
            cost, i = heapq.heappop(min_heap)
            if i in visit:
                continue
            
            total_cost += cost
            visit.add(i)
            for nei_cost, nei in adj[i]:
                if nei not in visit:
                    heapq.heappush(min_heap, [nei_cost, nei])
        return total_cost