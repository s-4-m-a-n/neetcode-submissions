class Solution:
    def maxProbability(self, n: int, edges: List[List[int]], succProb: List[float], start_node: int, end_node: int) -> float:
        # build adjacent list
        adj = defaultdict(list)
        for i in range(len(edges)):
            s, d = edges[i]
            prob = succProb[i]
            adj[s].append((d, prob))
            adj[d].append((s, prob))
        
        # find max prob path : dijkstra algorithm
        prob_heap = [(1.0, start_node)]
        heapq.heapify_max(prob_heap)

        visited = set()

        while prob_heap:
            p, curr = heapq.heappop_max(prob_heap)
            visited.add(curr)

            if curr == end_node:
                return p
            
            for neighbour, e_prob in adj[curr]:
                if neighbour not in visited:
                    heapq.heappush_max(prob_heap, (e_prob*p, neighbour))
            
        return 0

            