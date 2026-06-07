from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent))

import grafos_atv
import matplotlib.pyplot as plt
import networkx as nx
from matplotlib.lines import Line2D

""""
ARESTAS = [
    (0, 1, 4), (0, 2, 2), (1, 2, 1), (1, 3, 5),
    (2, 3, 8), (2, 4, 10), (3, 4, 2), (3, 5, 6),
    (4, 5, 3), (4, 6, 7), (5, 6, 1), (5, 7, 9),
    (6, 7, 4), (6, 8, 6), (7, 8, 2)
]
"""

# Formato (peso, u, v) para facilitar ordenação por peso, principalmente pro Prim e Kruskal
ARESTAS = [
    (4, 0, 1),
    (2, 0, 2),
    (1, 1, 2),
    (5, 1, 3),
    (8, 2, 3),
    (10, 2, 4),
    (2, 3, 4),
    (6, 3, 5),
    (3, 4, 5),
    (7, 4, 6),
    (1, 5, 6),
    (9, 5, 7),
    (4, 6, 7),
    (6, 6, 8),
    (2, 7, 8)
]

def build_graph():
    g = grafos_atv.GrafoPonderado(9)
    for p, u, v in ARESTAS:
        g.adicionar_aresta(u, v, p)
    return g

def criar_grafo_nx():
    G = nx.Graph()
    for peso, u, v in ARESTAS:
        G.add_edge(u, v, weight=peso)
    return G

def base_draw(ax, G, pos, titulo):
    nx.draw_networkx_edges(G, pos, edge_color="lightgray", width=2, ax=ax)
    nx.draw_networkx_nodes(G, pos, node_size=1800, node_color="lightblue", ax=ax)
    nx.draw_networkx_labels(G, pos, font_size=12, ax=ax)
    nx.draw_networkx_edge_labels(
        G, pos,
        edge_labels=nx.get_edge_attributes(G, "weight"),
        font_size=10,
        ax=ax
    )
    ax.set_title(titulo, fontsize=16, pad=12)
    ax.axis("off")

def destaque_edges(ax, G, pos, edges, cor="green", width=4, style="solid"):
    edgelist = [(u, v) for (u, v, *resto) in edges]
    nx.draw_networkx_edges(
        G, pos,
        edgelist=edgelist,
        edge_color=cor,
        width=width,
        style=style,
        ax=ax
    )

def save(fig, pasta, nome):
    path = pasta / nome
    fig.tight_layout()
    fig.savefig(path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Salvo: {path}")

# ----------------------------------------------------------------------- #

def main():
    out = Path("figuras_grafo")
    out.mkdir(exist_ok=True)

    grafo = build_graph()
    G = criar_grafo_nx()
    pos = nx.spring_layout(G, seed=42)

    # Grafo original
    fig, ax = plt.subplots(figsize=(10, 8))
    base_draw(ax, G, pos, "Grafo Ponderado Original")
    save(fig, out, "grafo_original.png")

    # Dijkstra
    dist0, pai0 = grafos_atv.dijkstra(grafo, 0)
    caminho_05 = grafos_atv.reconstruir_caminho(pai0, 5)
    caminho_08 = grafos_atv.reconstruir_caminho(pai0, 8)

    dist5, pai5 = grafos_atv.dijkstra(grafo, 5)
    caminho_50 = grafos_atv.reconstruir_caminho(pai5, 0)   # caminho de 5 até 0

    for caminho, nome, titulo in [
        (caminho_05, "dijkstra_0_5.png", "Menor caminho de 0 até 5"),
        (caminho_08, "dijkstra_0_8.png", "Menor caminho de 0 até 8"),
        (caminho_50, "dijkstra_5_0.png", "Menor caminho de 5 até 0"),
    ]:
        fig, ax = plt.subplots(figsize=(10, 8))
        base_draw(ax, G, pos, titulo)
        destaque_edges(ax, G, pos, list(zip(caminho[:-1], caminho[1:])), cor="dodgerblue", width=4)
        nx.draw_networkx_nodes(G, pos, nodelist=caminho, node_size=1800, node_color="mediumpurple", ax=ax)
        nx.draw_networkx_labels(G, pos, font_size=12, ax=ax)
        save(fig, out, nome)

    # Prim
    mst0, custo0, ordem0 = grafos_atv.prim(grafo, 0)
    mst6, custo6, ordem6 = grafos_atv.prim(grafo, 6)

    for mst, custo, nome, titulo in [
        (mst0, custo0, "mst_prim_0.png", "Árvore Geradora Mínima - Prim (Origem 0)"),
        (mst6, custo6, "mst_prim_6.png", "Árvore Geradora Mínima - Prim (Origem 6)"),
    ]:
        fig, ax = plt.subplots(figsize=(10, 8))
        base_draw(ax, G, pos, f"{titulo} (Custo total = {custo})")
        destaque_edges(ax, G, pos, mst, cor="green", width=4)
        nx.draw_networkx_nodes(G, pos, node_size=1800, node_color="lightblue", ax=ax)
        nx.draw_networkx_labels(G, pos, font_size=12, ax=ax)
        save(fig, out, nome)

    # Kruskal
    mst_k, custo_k, descartadas = grafos_atv.kruskal(9, ARESTAS)
    fig, ax = plt.subplots(figsize=(11, 8))
    base_draw(ax, G, pos, f"Árvore Geradora Mínima - Kruskal (Custo total = {custo_k})")
    destaque_edges(ax, G, pos, descartadas, cor="red", width=2, style="dashed")
    destaque_edges(ax, G, pos, mst_k, cor="green", width=4)
    nx.draw_networkx_nodes(G, pos, node_size=1800, node_color="lightblue", ax=ax)
    nx.draw_networkx_labels(G, pos, font_size=12, ax=ax)
    legend_elements = [
        Line2D([0], [0], color='green', lw=4, label='Arestas selecionadas'),
        Line2D([0], [0], color='red', lw=2, linestyle='dashed', label='Arestas descartadas')
    ]
    ax.legend(handles=legend_elements, loc='upper left')
    save(fig, out, "mst_kruskal.png")

    print("Resumo:")
    print("0 -> 5:", caminho_05, "custo =", dist0[5])
    print("0 -> 8:", caminho_08, "custo =", dist0[8])
    print("5 -> 0:", caminho_50, "custo =", dist5[0])
    print("Prim 0 custo =", custo0, "| ordem =", ordem0)
    print("Prim 6 custo =", custo6, "| ordem =", ordem6)
    print("Kruskal custo =", custo_k)

if __name__ == "__main__":
    main()
