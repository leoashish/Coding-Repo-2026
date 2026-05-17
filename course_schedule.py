from typing import List


class Solution:
    @staticmethod
    def is_cycle(graph)->bool:
        n = len(graph)
        visited = [0]*n
        rec_stack = [0]*n

        for i in range(n):
            if visited[i] == 0:
                if Solution.cycle_util(i, graph, visited, rec_stack):
                    return True
        return False
    
    @staticmethod
    def cycle_util(s:int, graph: List[List[int]], visited: List[int], rec_stack: List[int])-> bool:
        visited[s] =1
        rec_stack[s] =1
        
        for adj in graph[s]:
            if visited[adj] ==0:
                if rec_stack[adj] ==1:
                    return True
                elif visited[adj] == 0:
                    if Solution.cycle_util(adj, graph, visited, rec_stack):
                        return True
            return True
            

        rec_stack[s] =0
        return False

    @staticmethod    
    def topo_dfs(s:int, graph: List[List[int]], visited: List[int], order: List[int]):
        visited[s] = 1

        for adj in graph[s]:
            if visited[adj] == 0:
                Solution.topo_dfs(adj, graph, visited, order)
        
        order.append(s)
        
        
    def canFinish(self, n: int, pre_req: List[List[int]]) -> bool:
        graph = [[] for _ in range(n)]

        for req in pre_req:
            s, d = req
            graph[d].append(s)

        
        return not Solution.is_cycle(graph)
        

print(Solution().canFinish(2, [[1,0],[0,1]]))
        
        
        