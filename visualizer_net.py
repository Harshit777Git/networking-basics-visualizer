import networkx as nx
import matplotlib.pyplot as plt
import random

# --- 1. Data Simulation (Representing Network Structure and Traffic) ---

# A. Simulate Network Topology (Nodes and Links)
devices = [
    ("Router_1", {"type": "Router", "subnet": "192.168.1.0/24"}),o
    ("Switch_1", {"type": "Switch", "subnet": "192.168.1.0/24"}),
    ("Server_A", {"type": "Server", "subnet": "192.168.1.10"}),
    ("Client_PC", {"type": "Client", "subnet": "192.168.1.50"}),
    ("AP_2", {"type": "Access Point", "subnet": "10.0.0.1/24"}),
    ("Laptop_C", {"type": "Client", "subnet": "10.0.0.15"})
]

connections = [
    ("Router_1", "Switch_1"),
    ("Switch_1", "Server_A"),
    ("Switch_1", "Client_PC"),
    ("Router_1", "AP_2"),
    ("AP_2", "Laptop_C")
]

# B. Simulate Protocol Distribution (Traffic Analysis - L4/L7)
protocol_data = {
    "HTTP (Web/L7)": 350,
    "DNS (Resolution/L7)": 150,
    "TCP (Reliable/L4)": 250,
    "UDP (Fast/L4)": 100,
    "ICMP (Ping/L3)": 50,
}

# --- 2. Visualization Functions ---

def visualize_topology(ax, G):
    """Draws the network graph and highlights device roles."""
    
    # Define position layout for a clean visual
    pos = nx.spring_layout(G, seed=42)
    
    # Map device types to colors for visual distinction (Layer concepts)
    type_color_map = {
        "Router": "red",         # Layer 3
        "Switch": "blue",        # Layer 2
        "Server": "green",
        "Client": "gray",
        "Access Point": "purple" # Layer 2/3
    }
    
    node_colors = [type_color_map[data['type']] for node, data in G.nodes(data=True)]
    node_labels = {node: f"{node}\n({data['subnet']})" for node, data in G.nodes(data=True)}
    
    # Draw the nodes and edges
    nx.draw_networkx_nodes(G, pos, node_color=node_colors, node_size=3000, alpha=0.9, ax=ax)
    nx.draw_networkx_edges(G, pos, edge_color="black", width=2, alpha=0.6, ax=ax)
    
    # Draw labels (Device Name and IP/Subnet)
    nx.draw_networkx_labels(G, pos, labels=node_labels, font_size=8, font_weight='bold', ax=ax)
    
    ax.set_title("1. Network Topology (Devices, L1-L3 Subnetting)", fontsize=14)
    ax.axis("off") # Hide the axes

    # Add a simplified Legend
    legend_elements = [plt.Line2D([0], [0], marker='o', color='w', label=k, markerfacecolor=v, markersize=10)
                       for k, v in type_color_map.items()]
    ax.legend(handles=legend_elements, loc='lower left', title="Device Type (Role)")

def visualize_protocols(ax, data):
    """Draws a pie chart showing traffic distribution by protocol."""
    
    labels = data.keys()
    sizes = data.values()
    
    # Create an 'explode' effect for emphasis
    explode = [0.05] * len(labels)
    
    # Draw the pie chart
    ax.pie(
        sizes, 
        explode=explode, 
        labels=labels, 
        autopct='%1.1f%%', 
        startangle=140,
        textprops={'fontsize': 9, 'fontweight': 'bold'}
    )
    
    ax.set_title("2. Protocol Distribution (L4/L7 Traffic Analysis)", fontsize=14)
    ax.axis('equal') # Equal aspect ratio ensures that pie is drawn as a circle.

# --- 3. Main Execution Block ---

# Initialize the NetworkX graph object
Network = nx.Graph()
Network.add_nodes_from(devices)
Network.add_edges_from(connections)

# Create a figure with two subplots side-by-side
fig, axes = plt.subplots(1, 2, figsize=(16, 7))

# Plot the visualizations
visualize_topology(axes[0], Network)
visualize_protocols(axes[1], protocol_data)

# Add a main title for the entire project
plt.suptitle("Cisco Networking Basics: Python Visualization Project using Networkx Library", fontsize=18, fontweight='bold', y=1.02)
plt.tight_layout(rect=[0, 0, 1, 0.98]) # Adjust layout to make space for the main title
plt.show()