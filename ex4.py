from collections import deque

graph = dict()

def BFS(graph,start, dest):
	
	queue = deque()
	visited = {start}
	
	parent = {start: None}
	
	queue.append(start)
	
	while queue:
		node = queue.popleft()
		
		if node == dest:
			path = []
			while node is not None:
				path.append(node)
				node = parent[node]
			return path[::-1]
			
		
		edges = graph.get(node, [])
		for edge,weight in edges:
			if edge not in visited:
				visited.add(edge)
				parent[edge] = node
				queue.append(edge)
				
	return None

with open("dane0.txt","rt") as f:
	
	V = int(f.readline())
	
	for line in f:
		
		line = line.strip()
		
		if not line:
			continue
		
		l,r,w = line.split()
		
		w = int(w)
		
		if graph.get(l) == None:
			graph[l] = [(r,w)]
		else:
			graph.get(l).append((r,w))


residual = dict(graph)

print(graph)


print(BFS(graph,"S","T"))

# UPDATING THE GRAPH
# https://www.baeldung.com/cs/network-flow-edmonds-karp-algorithm
