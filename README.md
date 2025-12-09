# 🌐 Networking Basics Visualizer 🐍

## 🚀 Project Overview
This project, **Networking Basics Visualizer**, is a practical demonstration and reinforcement tool for the foundational concepts learned in the **Cisco Networking Academy's Networking Basics** certification.

It uses Python's powerful graph and data visualization libraries, **NetworkX** and **Matplotlib**, to transform abstract networking theory (like the OSI Model layers, subnetting, and protocol roles) into a clear, single-page visual dashboard.

---

## 🌟 Key Visualizations & Concepts Covered

The generated output features a two-panel dashboard, directly mapping to core networking concepts:

### 1. 🗺️ Network Topology Visualization (L1/L2/L3)
* **Goal:** Illustrates the structure and addressing of a small, simulated network.
* **Concepts Demonstrated:**
    * **Device Roles:** Nodes are color-coded to distinguish between Layer 3 (**Routers**), Layer 2 (**Switches**), and End Devices.
    * **Subnetting:** Device labels display assigned IP addresses and subnet masks, showing how the router connects different networks (`192.168.1.0/24` vs. `10.0.0.0/24`).

### 2. 📊 Protocol Distribution Dashboard (L4/L7)
* **Goal:** Breaks down simulated network traffic by protocol type.
* **Concepts Demonstrated:**
    * **OSI Model Application:** Quantifies traffic at the Transport Layer (**TCP** vs. **UDP**) and the Application Layer (**HTTP**, **DNS**).
    * **Protocol Hierarchy:** Clearly shows which protocols dominate a typical network (e.g., HTTP and the TCP support it relies on).

---

## ⚙️ How to Run the Project

### Prerequisites

You need Python installed. This script relies on the following two libraries:

```bash
pip install networkx matplotlib

### Execution
Clone this repository to your local machine:

```bash

git clone [https://github.com/Harshit777Git/networking-basics-visualizer.git](https://github.com/Harshit777Git/networking-basics-visualizer.git)
cd networking-basics-visualizer

## Navigate to the source directory and run the main script:

```bash

python src/visualize_net.py

### Expected Output
Running the script will generate and display a figure similar to the conceptual image below, showcasing the combined topology and protocol analysis.
<img width="1545" height="719" alt="conceptual_output" src="https://github.com/user-attachments/assets/653e0299-41ee-42bd-bb87-aebff8abbc4c" />
