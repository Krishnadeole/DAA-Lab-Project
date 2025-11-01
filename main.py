# Main file - integrates all 3 parts and gives final MST result
# This file runs combined output so we can compare both algorithms

from graph import get_graph
from prims import prim_mst
from kruskals import kruskal_mst

# getting cities + graph data from Mandar's file
cities, graph = get_graph()

# calling Prim's
prim_edges, prim_cost = prim_mst(graph)

# calling Kruskal's
kruskal_edges, kruskal_cost = kruskal_mst(graph)

print("\nPrim's Algorithm MST Result:")
print("Edges:", prim_edges)
print("Total Cost:", prim_cost)

print("\nKruskal's Algorithm MST Result:")
print("Edges:", kruskal_edges)
print("Total Cost:", kruskal_cost)

print("\nSuggested Better Route:")
if prim_cost < kruskal_cost:
    print("Prim's method is more cost effective")
else:
    print("Kruskal's method is more cost effective")
