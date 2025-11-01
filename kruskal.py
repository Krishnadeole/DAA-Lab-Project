# Kruskal's Algorithm - Krishna (Roll No. 63)

def find(parent, i):
    if parent[i] == i:
        return i
    return find(parent, parent[i])

def union(parent, rank, x, y):
    xroot = find(parent, x)
    yroot = find(parent, y)

    if rank[xroot] < rank[yroot]:
        parent[xroot] = yroot
    elif rank[xroot] > rank[yroot]:
        parent[yroot] = xroot
    else:
        parent[yroot] = xroot
        rank[xroot] += 1

def kruskal_mst(graph):
    result = []  # MST final edges
    i = 0        # index for sorted edges
    e = 0        # edges added to MST

    edges = graph['edges']
    edges = sorted(edges, key=lambda item: item[2])  # sort by weight

    parent = []
    rank = []

    for node in range(graph['vertices']):
        parent.append(node)
        rank.append(0)

    while e < graph['vertices'] - 1:
        u, v, w = edges[i]()
