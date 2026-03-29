import networkx as nx
import matplotlib.pyplot as plt

""" = nx.Graph()
G.add_node(1)
G.add_node(2)
G.add_node(3)
G.add_node(5)
G.add_node(6)
G.add_edge(1,2)

G.add_edge(2,3)

G.add_edge(3,4)

G.add_edge(4,5)
G.add_edge(5,6)

G.add_edge(1,6)
print(G.edges())
nx.draw(G)
plt.show()"""

"""
G = nx.Graph()
G=nx.complete_graph(180)
nx.draw(G)
plt.show()"""

"""G = nx.gnp_random_graph(5,0.3)
nx.draw(G)
plt.show()
print(G.nodes())
print(G.edges())"""



G = nx.barabasi_albert_graph(10, 2)
nx.draw(G)
plt.show()