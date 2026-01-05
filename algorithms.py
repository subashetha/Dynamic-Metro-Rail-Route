import networkx as nx
import math
import heapq

def get_shortest_path(G, source, target):
    """
    Computes the shortest path using Dijkstra's algorithm.
    """
    try:
        path = nx.dijkstra_path(G, source, target, weight='weight')
        cost = nx.dijkstra_path_length(G, source, target, weight='weight')
        return path, cost
    except nx.NetworkXNoPath:
        return None, float('inf')

def get_mst(G):
    """
    Computes the Minimum Spanning Tree using Prim's algorithm.
    """
    mst = nx.minimum_spanning_tree(G, weight='weight', algorithm='prim')
    cost = mst.size(weight='weight')
    return mst, cost

def heuristic_tsp_approximation(G, nodes_to_visit, start_node=None):
    """
    Approximation of TSP using a greedy nearest neighbor approach on the subgraph.
    Note: For a true Metro TSP, we calculate the shortest path distances between all pairs 
    of points of interest.
    """
    # 1. Create a distance matrix (or complete graph) for the nodes of interest
    tsp_nodes = list(nodes_to_visit)
    if start_node and start_node not in tsp_nodes:
        tsp_nodes.insert(0, start_node)
    elif start_node:
        # Move start_node to front
        tsp_nodes.remove(start_node)
        tsp_nodes.insert(0, start_node)
        
    n = len(tsp_nodes)
    if n <= 1:
        return tsp_nodes, 0

    # Calculate all-pairs shortest paths between these specific nodes
    dist_matrix = {}
    path_cache = {}
    
    for i in range(n):
        for j in range(n):
            if i != j:
                u, v = tsp_nodes[i], tsp_nodes[j]
                try:
                    length = nx.dijkstra_path_length(G, u, v, weight='weight')
                    dist_matrix[(u, v)] = length
                except:
                    dist_matrix[(u, v)] = float('inf')
    
    # 2. Branch and Bound Implementation
    # We solve TSP on the complete graph formed by the distance matrix of selected nodes.
    
    n_tsp = len(tsp_nodes)
    
    # State: [current_node, visited_mask, current_cost, path]
    # We'll use a recursive helper with pruning.
    
    best_cost = [float('inf')]
    best_path = [None]
    
    # Pre-compute adjacency for faster access
    adj = [[dist_matrix.get((tsp_nodes[i], tsp_nodes[j]), float('inf')) for j in range(n_tsp)] for i in range(n_tsp)]
    
    def branch_and_bound(curr_idx, visited, current_cost, path_indices):
        # Pruning
        if current_cost >= best_cost[0]:
            return

        # Base case: all visited, return to start
        if len(path_indices) == n_tsp:
            return_cost = adj[curr_idx][0] # Return to start (index 0)
            if return_cost != float('inf'):
                total_cost = current_cost + return_cost
                if total_cost < best_cost[0]:
                    best_cost[0] = total_cost
                    best_path[0] = path_indices + [0] # Complete cycle
            return

        # Iterate next possible nodes
        for next_idx in range(n_tsp):
            if next_idx not in visited:
                cost_to_next = adj[curr_idx][next_idx]
                if cost_to_next != float('inf'):
                    visited.add(next_idx)
                    branch_and_bound(next_idx, visited, current_cost + cost_to_next, path_indices + [next_idx])
                    visited.remove(next_idx)

    # Start B&B from index 0
    branch_and_bound(0, {0}, 0, [0])
    
    if best_path[0]:
        # Convert indices back to node names
        final_node_path = [tsp_nodes[i] for i in best_path[0]]
        return final_node_path, best_cost[0]
    else:
        # Fallback if no path found (disconnected)
        return tsp_nodes, float('inf')
