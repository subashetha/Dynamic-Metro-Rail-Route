import networkx as nx

def get_chennai_metro_graph():
    G = nx.Graph()
    
    # --- Blue Line Stations (Corridor 1) ---
    blue_line = [
        "Wimco Nagar", "Kaladipet", "Tollgate", "New Washermanpet", "Tondiarpet", 
        "Sir Theagaraya College", "Washermanpet", "Mannadi", "High Court", 
        "Central", "Government Estate", "LIC", "Thousand Lights", "AG-DMS", 
        "Teynampet", "Nandanam", "Saidapet", "Little Mount", "Guindy", 
        "Alandur", "Nanganallur Road", "Meenambakkam", "Airport"
    ]
    
    # Add Blue Line edges (approximate distances in relative units/km)
    # Using simple 1-2 unit distances for demo purposes, or varying slightly
    for i in range(len(blue_line) - 1):
        G.add_edge(blue_line[i], blue_line[i+1], weight=2.0, line="Blue")

    # --- Green Line Stations (Corridor 2) ---
    # Central is already in Blue Line, Alandur is already in Blue Line.
    # We must ensure node names match EXACTLY for interchanges.
    
    green_line_part1 = ["Central", "Egmore", "Nehru Park", "Kilpauk", "Pachaiyappa's College", 
                        "Shenoy Nagar", "Anna Nagar East", "Anna Nagar Tower", "Thirumangalam", 
                        "Koyambedu", "CMBT", "Arumbakkam", "Vadapalani", "Ashok Nagar", 
                        "Ekkattuthangal", "Alandur"]
    
    green_line_part2 = ["Alandur", "St. Thomas Mount"] # Continues from Alandur
    
    # Add Green Line edges
    for i in range(len(green_line_part1) - 1):
        G.add_edge(green_line_part1[i], green_line_part1[i+1], weight=2.0, line="Green")
        
    for i in range(len(green_line_part2) - 1):
        G.add_edge(green_line_part2[i], green_line_part2[i+1], weight=2.0, line="Green")

    # Add positions for visualization (Approximate layout)
    # This is a hardcoded layout to make the map look somewhat realistic or at least organized.
    # Central is roughly (0, 0)
    pos = {}
    
    # Helper to clean/set coords
    # Blue Line: North-East to South-West
    # Let's map them somewhat linearly for simplicity but with a curve
    
    # Wimco Nagar (North) -> Central (Center) -> Airport (South)
    # Green: Central (Center) -> Loop West -> Alandur (South) -> St Thomas Mount
    
    # Central at (0, 10)
    # Blue Line North of Central
    blue_north = blue_line[:blue_line.index("Central")]
    for i, station in enumerate(reversed(blue_north)):
        pos[station] = (1 + i*0.5, 12 + i*1.2)
        
    # Blue Line South of Central
    blue_south = blue_line[blue_line.index("Central"):]
    # Central is index 0 here
    for i, station in enumerate(blue_south):
        pos[station] = (0 + i*0.5, 10 - i*1.2) # Trending South-East
        
    # Green Line Loop (Central to Alandur)
    # This part goes West then South then East to Alandur
    green_loop = green_line_part1[green_line_part1.index("Central")+1 : green_line_part1.index("Alandur")]
    
    # Calculate steps for the arc
    import numpy as np
    radius = 8
    center_arc = ( -5, 5 )
    angles = np.linspace(np.pi/4, -np.pi/2, len(green_loop))
    
    for i, station in enumerate(green_loop):
        # Just manual placement for better visual distinctness
        # Egmore to Ekkattuthangal
        x = -4 - (i % 4)
        y = 9 - i
        pos[station] = (x, y)

    # St Thomas Mount
    pos["St. Thomas Mount"] = (pos["Alandur"][0] + 1, pos["Alandur"][1] - 1)
    
    # Fix collisions or overlaps if any (basic check)
    # Ensure Central and Alandur are consistent
    # They are set by the Blue Line loop first.
    
    return G, pos
