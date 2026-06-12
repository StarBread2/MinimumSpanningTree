import matplotlib
matplotlib.use('Agg')

import tkinter as tk
from tkinter import messagebox, ttk
import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class MST:
    def __init__(self, master):
        self.master = master
        self.master.title("Minimum Spanning Trwee")
        self.graph = nx.Graph()
        self.mst_edges = []
        self.mst_nodes = set()

        #MAIN FRAME
        main_frame = tk.Frame(master)
        main_frame.pack(fill="both", expand=True)
        main_frame.configure(bg="#2E2E2E")

        #UI FRAME
        self.UI_frame = tk.Frame(main_frame)
        self.UI_frame.pack(side="left", padx=10, pady=10, fill="y")
        
        #GRAPH
        self.graph_frame = tk.Frame(main_frame)
        self.graph_frame.pack(side="right", expand=True, fill="both")

        #DARK THEME BORDERS
        self.master.configure(bg="#2E2E2E")
        self.UI_frame.configure(bg="#2E2E2E")

        #MATPLOT LIBRARY
        self.fig, self.ax = plt.subplots(figsize=(8, 6))
        self.algorithm_status_text = self.fig.text(0.51, 0.95, "Input some nodes lil bro", ha='center', fontsize=12, color='black')

        #PUT MATPLOTLIBRARY TO CANVAS
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.graph_frame)
        self.canvas.get_tk_widget().pack(expand=True, fill="both")

        #VERTEX INPUTS
        self.vert_inputs = ttk.LabelFrame(self.UI_frame, text="Vertex Input", padding=(10, 10))
        self.vert_inputs.configure(relief="raised", borderwidth=2)
        self.vert_inputs.pack(fill="x", pady=(0, 10))

        self.vert_label = ttk.Label(self.vert_inputs, text="Vertex ID:")
        self.vert_label.pack(side="left", padx=(0, 5))

        self.vertexA_bar = ttk.Entry(self.vert_inputs)
        self.vertexA_bar.pack(side="left", fill="x", expand=True)

        self.add_vertex_button = ttk.Button(self.vert_inputs, text="Add Vertex", command=self.add_vertex)
        self.add_vertex_button.pack(side="left", padx=(5, 0))

        

        #EDGE INPUTS
        self.edge_inputs = ttk.LabelFrame(self.UI_frame, text="Vertex Edge Input", padding=(10, 10))
        self.edge_inputs.pack(fill="x", pady=(0, 10))

        self.edge_label = ttk.Label(self.edge_inputs, text="Source Vertex:")
        self.edge_label.pack(fill="x")

        self.edge_bar = ttk.Entry(self.edge_inputs)
        self.edge_bar.pack(fill="x", padx=(0, 5))

        self.tarEdge_label = ttk.Label(self.edge_inputs, text="Target Vertex:")
        self.tarEdge_label.pack(fill="x")

        self.tarEdge_bar = ttk.Entry(self.edge_inputs)
        self.tarEdge_bar.pack(fill="x", padx=(0, 5))

        self.edgeCost_label = ttk.Label(self.edge_inputs, text="Edge Cost:")
        self.edgeCost_label.pack(fill="x")

        self.edgeCost_bar = ttk.Entry(self.edge_inputs)
        self.edgeCost_bar.pack(fill="x", padx=(0, 5))

        self.addEdge_button = ttk.Button(self.edge_inputs, text="Start Edging", command=self.add_edge)
        self.addEdge_button.pack(pady=(5, 0))

        #MST ALGORITHM
        self.MST_frame = ttk.LabelFrame(self.UI_frame, text="MST Greedy Algorithms", padding=(10, 10))
        self.MST_frame.pack(fill="x", pady=(0, 10))

        self.kruskal_button = ttk.Button(self.MST_frame, text="Kruskal's Algorithm", command=self.run_kruskal)
        self.kruskal_button.pack(pady=(5, 0))

        self.prim_button = ttk.Button(self.MST_frame, text="Prim's Algorithm", command=self.run_prim)
        self.prim_button.pack(pady=(5, 0))

        self.boruvka_button = ttk.Button(self.MST_frame, text="Borůvka's Algorithm", command=self.run_boruvka)
        self.boruvka_button.pack(pady=(5, 0))


        #MINIMUM PATH A TO B ALGORITHMS
        self.AtoB_frame = ttk.LabelFrame(self.UI_frame, text="Minumum A to B Path Algorithms", padding=(10, 10))
        self.AtoB_frame.pack(fill="x", pady=(0, 10))

        #VERTEX A
        self.vertexA_MPAB_label = ttk.Label(self.AtoB_frame, text="Vertex A:")
        self.vertexA_MPAB_label.pack(side="left", padx=(20, 5), anchor="w")

        self.vertexA_MPAB_bar = ttk.Entry(self.AtoB_frame, width=5)
        self.vertexA_MPAB_bar.pack(side="left", padx=(5, 0))
        #VERTEX A

        #VERTEX B
        self.vertexB_MPAB_label = ttk.Label(self.AtoB_frame, text="Vertex B:")
        self.vertexB_MPAB_label.pack(side="left", padx=(20, 5), anchor="w")

        self.vertexB_MPAB_bar = ttk.Entry(self.AtoB_frame, width=5)
        self.vertexB_MPAB_bar.pack(side="left", padx=(5, 0))
        #VERTEX B

        #(BUTTONS) MINIMUM A TO B ALGO
        self.AtoB_Button_frame = ttk.LabelFrame(self.UI_frame, padding=(0, 0))
        self.AtoB_Button_frame.pack(fill="x", pady=(0, 0))

        self.dickTras_button = ttk.Button(self.AtoB_Button_frame, text="Dijkstra's Algorithm", command=self.run_dijkstra)
        self.dickTras_button.pack(pady=(0, 5), padx=(10, 0))

        self.dial_button = ttk.Button(self.AtoB_Button_frame, text="Dial's Algorithm", command=self.run_dial)
        self.dial_button.pack(pady=(0, 5), padx=(10, 0))

        #CLEAR GRAPH
        self.clear_button = ttk.Button(self.UI_frame, text="Clear Graph", command=self.clear_graph)
        self.clear_button.pack(side="left", pady=(10, 0), padx=(60, 0))

        self.clear_col_button = ttk.Button(self.UI_frame, text="Clear Color", command=self.reset_graph_colors)
        self.clear_col_button.pack(side="left", pady=(10, 0), padx=(10, 0))

        #VISUALISE GRAPH
        self.visualize_graph()

    def add_vertex(self):
        self.reset_graph_colors()

        vertex_id = self.vertexA_bar.get()
        if vertex_id:
            if vertex_id not in self.graph.nodes:
                self.graph.add_node(vertex_id)
                self.visualize_graph()
            else:
                messagebox.showwarning("Warning", f"Node '{vertex_id}' already exists.")
        else:
            messagebox.showwarning("Warning", "Please enter a valid vertex ID.")
        self.vertexA_bar.delete(0, tk.END)

    def add_edge(self):
        self.reset_graph_colors()

        source = self.edge_bar.get()
        target = self.tarEdge_bar.get()
        weight = self.edgeCost_bar.get()

        if source and target and weight:
            try:
                weight = float(weight)
                if source in self.graph.nodes and target in self.graph.nodes:
                    self.graph.add_edge(source, target, weight=weight)
                    self.visualize_graph()
                else:
                    messagebox.showwarning("Warning", "Both vertex must exist.")
            except ValueError:
                messagebox.showerror("Error", "Edge must be a number.")
            self.edge_bar.delete(0, tk.END)
            self.tarEdge_bar.delete(0, tk.END)
            self.edgeCost_bar.delete(0, tk.END)

    def run_kruskal(self):
        self.reset_graph_colors()

        self.reset_graph_colors()
        if not self.graph.edges:
            messagebox.showwarning("Warning", "No edges in the graph.")
            return
        mst_edges = list(nx.minimum_spanning_edges(self.graph, algorithm='kruskal', data=True))
        self.animate_mst(mst_edges, "Kruskal's Algorithm")

    def run_prim(self):
        self.reset_graph_colors()

        self.reset_graph_colors()
        if not self.graph.edges:
            messagebox.showwarning("Warning", "No edges in the graph.")
            return
        mst_edges = list(nx.minimum_spanning_edges(self.graph, algorithm='prim', data=True))
        self.animate_mst(mst_edges, "Prim's Algorithm")

    def run_boruvka(self):
        self.reset_graph_colors()

        self.reset_graph_colors()
        if not self.graph.edges:
            messagebox.showwarning("Warning", "No edges in the graph.")
            return
        # Borůvka's algorithm implementation
        mst_edges = list(nx.minimum_spanning_edges(self.graph, algorithm='boruvka', data=True))
        self.animate_mst(mst_edges, "Borůvka's Algorithm")

    def reset_graph_colors(self):
        self.mst_edges.clear()
        self.mst_nodes.clear()

        self.visualize_graph()

    def animate_mst(self, mst_edges, algorithm_name):
        self.algorithm_status_text.set_text(f"{algorithm_name}")
        total_cost = 0

        def animate_step(index):
            if index < len(mst_edges):
                u, v, d = mst_edges[index]
                self.mst_edges.append((u, v))
                self.mst_nodes.update([u, v])
                total_cost = sum(d['weight'] for _, _, d in mst_edges[:index + 1])
                self.visualize_graph(total_cost)
                self.master.after(1000, lambda: animate_step(index + 1))
            else:
                self.algorithm_status_text.set_text(f"{algorithm_name} Completed")

        animate_step(0)

    def visualize_graph(self, total_cost=None):
        self.ax.clear()
        pos = nx.spring_layout(self.graph, seed=42)

        #NODES
        node_colors = ['red' if node in self.mst_nodes else 'lightblue' for node in self.graph.nodes]
        nx.draw_networkx_nodes(self.graph, pos, node_color=node_colors, ax=self.ax, node_size=700)

        #EDGES
        edges = self.graph.edges()
        edge_colors = ['red' if (u, v) in self.mst_edges or (v, u) in self.mst_edges else 'black' for u, v in edges]
        nx.draw_networkx_edges(self.graph, pos, edge_color=edge_colors, ax=self.ax, width=2)

        #EDGE LABELS
        edge_labels = nx.get_edge_attributes(self.graph, 'weight')
        nx.draw_networkx_edge_labels(self.graph, pos, edge_labels=edge_labels, ax=self.ax, font_color='black')

        #TOTAL COST
        if total_cost is not None:
            self.ax.text(0.5, 1.03, f"MST: {total_cost}", fontsize=12, ha='center', transform=self.ax.transAxes)

        #NODE LABELS
        nx.draw_networkx_labels(self.graph, pos, ax=self.ax, font_size=10, font_color='black')
        if total_cost is None:
            self.ax.set_title("Graph Visualization")
        self.canvas.draw()

    def clear_graph(self):
        self.graph.clear()
        self.reset_graph_colors()
        messagebox.showinfo("Graph Cleared", "The graph has been cleared.")
        self.visualize_graph()


    def run_dijkstra(self):
        self.reset_graph_colors()

        source = self.vertexA_MPAB_bar.get()
        target = self.vertexB_MPAB_bar.get()
        
        #MAIN
        if source and target and source in self.graph.nodes and target in self.graph.nodes:
            try:
                #MAIN
                path = nx.dijkstra_path(self.graph, source=source, target=target, weight='weight')
                path_edges = [(path[i], path[i + 1]) for i in range(len(path) - 1)]
                self.animate_path_dijikstra(path_edges, "Dijkstra's Algorithm")
            except nx.NetworkXNoPath:
                messagebox.showinfo("No Path", f"No path exists between {source} and {target}.")
        else:
            messagebox.showwarning("Warning", "Please enter valid source and target vertices.")

    def animate_path_dijikstra(self, path_edges, algorithm_name):
        self.algorithm_status_text.set_text(f"{algorithm_name}")
        self.reset_graph_colors()
        
        total_cost = 0

        def animate_step(index):
            nonlocal total_cost
            if index < len(path_edges):
                #TOTAL COST += CURRENT EDGE
                u, v = path_edges[index]
                edge_weight = self.graph[u][v].get('weight', 0)
                total_cost += edge_weight
                
                #HIGHLIGHT
                self.mst_edges.append((u, v))
                self.mst_nodes.update([u, v])
                
                #UPDATE
                self.visualize_graph(total_cost)
                
                #NEXT
                self.master.after(1000, lambda: animate_step(index + 1))
            else:
                self.algorithm_status_text.set_text(f"{algorithm_name} Completed")

        animate_step(0)


    def run_dial(self):
        self.reset_graph_colors()

        vertexA = self.vertexA_MPAB_bar.get()
        vertexB = self.vertexB_MPAB_bar.get()

        #ERROR CATCHER
        if not vertexA or not vertexB:
            messagebox.showwarning("Warning", "Vertex A and B is empty")
            return
        if vertexA not in self.graph.nodes or vertexB not in self.graph.nodes:
            messagebox.showwarning("Warning", "Vertex A or B is nonexistend lil bro")
            return

        #HEHE
        try:
            path = nx.dijkstra_path(self.graph, source=vertexA, target=vertexB, weight='weight')
            path_edges = [(path[i], path[i + 1]) for i in range(len(path) - 1)]
            self.animate_path_dial(path_edges, "Dial's Algorithm")  # Visualize the path
        except nx.NetworkXNoPath:
            messagebox.showinfo("No Path", f"No path found between {vertexA} and {vertexB}.")

    def animate_path_dial(self, path_edges, algorithm_name):
        self.algorithm_status_text.set_text(f"{algorithm_name}")

        def animate_step(index, total_cost=0):
            #IF ANIMATING IS FINISHED
            if index < len(path_edges):
                u, v = path_edges[index]
                self.mst_edges.append((u, v))  #EDGES
                self.mst_nodes.update([u, v])  #NODES
                
                #TOTAL COST
                edge_cost = self.graph[u][v].get('weight', 1) 
                total_cost += edge_cost

                self.visualize_graph(total_cost)
                
                self.master.after(1000, lambda: animate_step(index + 1))
            else:
                self.algorithm_status_text.set_text(f"{algorithm_name} Completed with Cost: {total_cost}")

        animate_step(0)


def main():
    GUI = tk.Tk()
    app = MST(GUI)
    GUI.mainloop()

if __name__ == "__main__":
    main()
