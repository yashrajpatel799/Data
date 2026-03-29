# # import networkx as nx
# # import matplotlib.pyplot as pt
# # g=nx.barbell_graph(4 , 2)
# # nx.draw(g,with_labels=True)
# # pt.show()

# import networkx as nx
# import matplotlib.pyplot as py
# # u=nx.graph()

# # g=nx.digraph()
# # g.nodes
# # Nodeview(()) 
# # g.add_nodes_from([i for i in range(5)])
# # list(g.nodes())
# # g.edges()
# # g.out_edges()
# # g.in_edge()
# # g.add_edge(1,2)

# # g.out_edges(1,2)
# # g.in_edge(1,2)
# import networkx as nx
# import matplotlib.pyplot as py

# # Create an undirected graph (not used later)
# u = nx.Graph()

# # Create a directed graph
# g = nx.DiGraph()

# # Initially, g.nodes is empty
# print("Initial nodes:", list(g.nodes))  # Output: []

# # Add nodes 0 through 4
# g.add_nodes_from(range(5))
# print("Nodes after adding:", list(g.nodes))  # Output: [0, 1, 2, 3, 4]

# # Check edges before adding any
# print("Edges before adding:", list(g.edges))  # Output: []

# # Add a directed edge from node 1 to node 2
# g.add_edge(1, 2)

# # Check all edges
# print("Edges after adding:", list(g.edges))  # Output: [(1, 2)]

# # Check outgoing edges from node 1
# print("Outgoing edges from 1:", list(g.out_edges(1)))  # Output: [(1, 2)]

# # Check incoming edges to node 2
# print("Incoming edges to 2:", list(g.in_edges(2)))  # Output: [(1, 2)]


a=1
b=2
c=4
d=5
print(a,'\t',b ,'\n' ,c,'\t',d)
print('\n')
