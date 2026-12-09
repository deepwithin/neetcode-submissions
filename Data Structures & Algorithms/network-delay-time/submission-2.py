import heapq
from collections import defaultdict
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # its basically Dijkstra, I need to find shortest path
        # we should make a dict of src -> tgt, cost
        # then we follow the similar approach as A*,
        # so we should use min heap

        graph = defaultdict(set) # map node to [node1_idx, node2_idx] 
        costs = [float("inf")]*n

        for i in range(len(times)):
            ui = times[i][0]
            graph[ui].add(i)

        # print(f"{graph=}")
        # print(f"{costs=}")

        # begin a queue from first node
        pq = []
        seen = set()
        heapq.heappush(pq, [0, k]) # cost, node
        costs[k-1] = 0

        # print(f"{pq=}\n=====")

        while pq:
            # print(f"BFS itr ---")
            # obtain the node with lowest cost
            cost, node = heapq.heappop(pq)
            if node in seen:
                continue
            seen.add(node) # we've explored it once

            # explore all the children
            for node_idx in graph[node]:
                # print(f"  {node}>> looking at {times[node_idx]}")
                ui = times[node_idx][0] # node id
                vi = times[node_idx][1] # child
                ti = times[node_idx][2] # step cost
                # what's the new cost?
                new_cost = cost + ti
                # print(f"  {new_cost=}")
                # is it lower than previous one?
                if new_cost < costs[vi-1]:
                    costs[vi-1] = new_cost
                heapq.heappush(pq, [new_cost, vi])

            # print(f"{pq=}")
            # print(f"{costs=}")
            # print(f"{seen=}")

        if len(seen) == n:
            return max(costs)
        else:
            return -1
            


