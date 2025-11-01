# Prim's Algorithm by Anshul Shahu Roll no 21
# this code is finding Minimum Spanning Tree using Prim's approach
# I wrote this code simple so that I can understand while explaining

import sys

def prim_mst(graph):
    n = len(graph)  # total number of cities
    selected = [False] * n  # to check visited
    selected[0] = True  # starting city (first one)

    mst_edges = []  # store final selected edges
    total_cost = 0

    # this loop keeps selecting (n-1) edges
    for _ in range(n - 1):
        minimum = sys.maxsize
        x = 0
        y = 0

        # searching minimum weight edge from visited→unvisited
        for i in range(n):
            if selected[i]:
                for j in range(n):
                    if not selected[j] and graph[i][j] != 0:
                        if graph[i][j] < minimum:
                            minimum = graph[i][j]
                            x = i
                            y = j

        mst_edges.append((x, y, minimum))
        total_cost += minimum
        selected[y] = True  # this new city added to MST

    return mst_edges, total_cost
