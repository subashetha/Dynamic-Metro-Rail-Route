import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
from metro_data import get_chennai_metro_graph
from algorithms import get_shortest_path, get_mst, heuristic_tsp_approximation

# --- Configuration & Styling ---
st.set_page_config(page_title="Dynamic Metro Route", layout="wide", page_icon="🚇")

# Custom CSS for "Premium" feel
st.markdown("""
<style>
    .reportview-container {
        background: #0e1117;
    }
    .main .block-container {
        padding-top: 2rem;
    }
    h1 {
        color: #00e5ff;
        font-family: 'Helvetica Neue', sans-serif;
        text-align: center;
        text-transform: uppercase;
        font-weight: 800;
        letter-spacing: 2px;
        text-shadow: 0 0 10px #00e5ff;
    }
    h2, h3 {
        color: #e0e0e0;
        font-family: 'Segoe UI', sans-serif;
    }
    .stButton>button {
        background-color: #00e5ff;
        color: #000;
        font-weight: bold;
        border-radius: 20px;
        border: none;
        padding: 10px 24px;
        transition: all 0.3s;
    }
    .stButton>button:hover {
        background-color: #ffffff;
        box-shadow: 0 0 15px #00e5ff;
        transform: scale(1.05);
    }
    .sidebar-content {
        background-color: #161b22;
    }
    div.stSelectbox > div > div > div {
        background-color: #1f2937;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# --- Data Loading ---
G, pos = get_chennai_metro_graph()

# --- Helper: Visualization ---
def draw_graph(G, pos, path_edges=None, mst_edges=None, title="Metro Network"):
    fig, ax = plt.subplots(figsize=(12, 8))
    fig.patch.set_facecolor('#0e1117')
    ax.set_facecolor('#0e1117')
    
    # Draw all edges (Background)
    # Filter colors by line attribute if meaningful, else gray
    
    # Separate edges by line for color
    blue_edges = [(u, v) for u, v, d in G.edges(data=True) if d.get('line') == 'Blue']
    green_edges = [(u, v) for u, v, d in G.edges(data=True) if d.get('line') == 'Green']
    
    # Draw basic network
    nx.draw_networkx_edges(G, pos, edgelist=blue_edges, edge_color='#0077be', width=2, alpha=0.3, ax=ax)
    nx.draw_networkx_edges(G, pos, edgelist=green_edges, edge_color='#00ff00', width=2, alpha=0.3, ax=ax)
    
    # Draw nodes
    nx.draw_networkx_nodes(G, pos, node_size=100, node_color='#ffffff', alpha=0.8, ax=ax)
    
    # Draw labels (optional, maybe too crowded, show only path relevant?)
    # Showing all labels for now with small font
    nx.draw_networkx_labels(G, pos, font_size=6, font_color='#aaaaaa', ax=ax)

    # Highlight Path
    if path_edges:
        nx.draw_networkx_edges(G, pos, edgelist=path_edges, edge_color='#ff00ff', width=4, ax=ax, style='solid')
        nx.draw_networkx_edges(G, pos, edgelist=path_edges, edge_color='#ffffff', width=1, ax=ax, style='dotted')

    # Highlight MST
    if mst_edges:
        nx.draw_networkx_edges(G, pos, edgelist=mst_edges, edge_color='#ffff00', width=3, ax=ax)

    ax.set_title(title, color='white', fontsize=15)
    ax.axis('off')
    return fig

# --- Main Interface ---
st.title("🚇 Chennai Metro Dynamic Route Planner")

# Sidebar
st.sidebar.title("Navigation")
mode = st.sidebar.radio("Select Mode", ["Route Finder (Dijkstra)", "Infrastructure Cost (MST)", "Multi-Stop Planner (TSP)"])

st.sidebar.markdown("---")
st.sidebar.info("Visualize and compute optimal routes across the Chennai Metro network.")

# --- Mode 1: Route Finder ---
if mode == "Route Finder (Dijkstra)":
    st.header("📍 Find Shortest Route")
    col1, col2 = st.columns(2)
    
    all_stations = sorted(list(G.nodes()))
    
    with col1:
        start_node = st.selectbox("Start Station", all_stations, index=all_stations.index("Central") if "Central" in all_stations else 0)
    with col2:
        end_node = st.selectbox("Destination Station", all_stations, index=all_stations.index("Airport") if "Airport" in all_stations else 1)
        
    if st.button("Find Route"):
        if start_node == end_node:
            st.warning("Start and Destination are the same!")
        else:
            path, cost = get_shortest_path(G, start_node, end_node)
            if path:
                st.success(f"Path Found! Total Distance Cost: {cost}")
                st.write(f"**Route:** {' → '.join(path)}")
                
                # Convert path nodes to edges for visualization
                path_edges = list(zip(path, path[1:]))
                fig = draw_graph(G, pos, path_edges=path_edges, title=f"Route: {start_node} to {end_node}")
                st.pyplot(fig)
            else:
                st.error("No path found.")

# --- Mode 2: MST ---
elif mode == "Infrastructure Cost (MST)":
    st.header("🕸️ Minimum Spanning Tree (Prim's Algorithm)")
    st.markdown("Visualizing the minimum infrastructure needed to connect all stations.")
    
    if st.button("Generate MST"):
        mst_graph, cost = get_mst(G)
        st.info(f"Minimum Connection Cost: {cost}")
        
        mst_edges = list(mst_graph.edges())
        fig = draw_graph(G, pos, mst_edges=mst_edges, title="Minimum Spanning Tree")
        st.pyplot(fig)

# --- Mode 3: TSP ---
elif mode == "Multi-Stop Planner (TSP)":
    st.header("🔄 Multi-Stop Route Optimizer (TSP)")
    st.markdown("Select multiple stations to visit in the most optimal order.")
    
    all_stations = sorted(list(G.nodes()))
    selected_stops = st.multiselect("Select Stations to Visit", all_stations)
    
    start_point = st.selectbox("Start Point (Optional, included in stops)", all_stations)
    
    if st.button("Optimize Route"):
        if len(selected_stops) < 2:
            st.warning("Please select at least 2 stations.")
        else:
            # unique stops
            stops_set = set(selected_stops)
            stops_set.add(start_point)
            
            # Using approximation/heuristic
            optimal_order, cost = heuristic_tsp_approximation(G, list(stops_set), start_node=start_point)
            
            st.success(f"Optimized Sequence Cost: {cost}")
            st.write(f"**Sequence:** {' → '.join(optimal_order)}")
            
            # Visualize
            path_edges = []
            # We need to trace the actual path in the graph between these high-level TSP nodes
            full_path_edges = []
            
            for i in range(len(optimal_order) - 1):
                u, v = optimal_order[i], optimal_order[i+1]
                p, _ = get_shortest_path(G, u, v)
                if p:
                    full_path_edges.extend(list(zip(p, p[1:])))
            
            fig = draw_graph(G, pos, path_edges=full_path_edges, title="Optimized Multi-Stop Route")
            st.pyplot(fig)

st.sidebar.markdown("---")
st.sidebar.text("Built with Streamlit & NetworkX")
