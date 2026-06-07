# Código não utilizado, mas ele deu a ideia inicial de como criar o grafo e plotar usando o NetworkX. 
# O código final ficou mais organizado e modularizado, mas esse aqui pode servir como referência rápida para a estrutura básica.

import networkx as nx
import matplotlib.pyplot as plt

# Lista de arestas do grafo (u, v, peso)
arestas = [
    (0, 1, 4), (0, 2, 2), (1, 2, 1), (1, 3, 5),
    (2, 3, 8), (2, 4, 10), (3, 4, 2), (3, 5, 6),
    (4, 5, 3), (4, 6, 7), (5, 6, 1), (5, 7, 9),
    (6, 7, 4), (6, 8, 6), (7, 8, 2)
]

G = nx.Graph()

for u, v, peso in arestas:
    G.add_edge(u, v, weight=peso)

# Layout circular costuma ficar bonito para grafo pequeno
pos = nx.circular_layout(G)

plt.figure(figsize=(10, 8))
nx.draw(
    G, pos,
    with_labels=True,
    node_size=2400,
    font_size=16,
    width=2
)

# Rótulos das arestas com os pesos
labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels, font_size=10)

plt.title("Grafo Ponderado Não Direcionado")
plt.tight_layout()
plt.savefig("grafo_ponderado.png", dpi=300, bbox_inches="tight")
plt.show()