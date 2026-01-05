# Dynamic Metro Rail Route Planner

An interactive web-based application to visualize and compute optimal routes across the Chennai Metro network.

## Features

- **Route Finder**: Calculates the shortest path between two stations using **Dijkstra’s Algorithm**.
- **Infrastructure Cost**: Visualizes the Minimum Spanning Tree (MST) using **Prim’s Algorithm** to show minimum connectivity requirements.
- **Multi-Stop Planner**: Optimizes a route through multiple selected stations using **TSP (Traveling Salesman Problem)** logic.
- **Dynamic Visualization**: Uses NetworkX and Matplotlib to render the metro map dynamically.

## Tech Stack

- **Frontend**: Streamlit (Python)
- **Graph Logic**: NetworkX
- **Visualization**: Matplotlib
- **Language**: Python

## Setup & Running

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the application:
   ```bash
   streamlit run app.py
   ```

## Project Structure

- `app.py`: Main Streamlit application entry point.
- `metro_data.py`: logical representation of the Chennai Metro network (Nodes, Edges, Positions).
- `algorithms.py`: Implementation of Dijkstra, Prim's, and TSP algorithms.
