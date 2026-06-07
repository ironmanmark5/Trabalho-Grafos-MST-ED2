from math import inf
import heapq

class GrafoPonderado:
    def __init__(self, num_vertices: int):
        self.num_vertices = num_vertices
        self.lista_adj = []

        for _ in range(num_vertices):
            self.lista_adj.append([])

    def adicionar_aresta(self, origem: int, destino: int, peso: int) -> None:
        self.lista_adj[origem].append((destino, peso))
        self.lista_adj[destino].append((origem, peso))

    def exibir(self):
        for vertice in range(self.num_vertices):
            print(f"{vertice}: {self.lista_adj[vertice]}")

    def get_lista_adj(self, vertice):
        return self.lista_adj[vertice]

class UnionFind:
    def __init__(self, n):
        self.pai = list(range(n))

    def find(self, x):
        if self.pai[x] != x:
            self.pai[x] = self.find(self.pai[x])

        return self.pai[x]

    def union(self, a, b):
        raizA = self.find(a)
        raizB = self.find(b)

        if raizA != raizB:
            self.pai[raizB] = raizA
    
def dijkstra(grafo: GrafoPonderado, origem: int):
    n_vertices = grafo.num_vertices
    dist = [inf] * n_vertices
    pai = [None] * n_vertices
    dist[origem] = 0
    fila = [(0, origem)]

    while fila:
        distancia, vertice_atual = heapq.heappop(fila)
        if distancia > dist[vertice_atual]:
            continue

        for vizinho, peso in grafo.get_lista_adj(vertice_atual):
            nova_distancia = dist[vertice_atual] + peso

            if nova_distancia < dist[vizinho]:
                dist[vizinho] = nova_distancia
                pai[vizinho] = vertice_atual
                heapq.heappush(fila, (nova_distancia, vizinho))
                
    return dist, pai

def reconstruir_caminho(pai, destino): # Para o Dijkstra
    caminho = []
    vertice_atual = destino

    while vertice_atual is not None:
        caminho.append(vertice_atual)
        vertice_atual = pai[vertice_atual]

    return caminho[::-1]

def prim(grafo: GrafoPonderado, origem: int):
    visitado = set([origem])
    arestas = []
    ordem_vertices = [origem]

    for v, peso in grafo.get_lista_adj(origem):
        heapq.heappush(arestas, (peso, origem, v))

    mst = []
    custo = 0

    while arestas:
        peso, u, v = heapq.heappop(arestas)

        if v in visitado:
            continue

        visitado.add(v)
        ordem_vertices.append(v)
        mst.append((u, v, peso))
        custo += peso

        for prox, p in grafo.get_lista_adj(v):
            if prox not in visitado:
                heapq.heappush(arestas,(p, v, prox))

    return mst, custo, ordem_vertices

def kruskal(num_vertices: int, arestas):
    arestas.sort()
    uf = UnionFind(num_vertices)
    mst = []
    custo = 0
    descartadas = []

    for peso, v, u in arestas:
        if uf.find(u) != uf.find(v):
            uf.union(u, v)
            mst.append((u, v, peso))
            custo += peso
        else:
            descartadas.append((u, v, peso))
    return mst, custo, descartadas





if __name__ == "__main__":
    grafo_ponderado = GrafoPonderado(9)
    
    grafo_ponderado.adicionar_aresta(0, 1, 4)
    grafo_ponderado.adicionar_aresta(0, 2, 2)
    grafo_ponderado.adicionar_aresta(1, 2, 1)
    grafo_ponderado.adicionar_aresta(1, 3, 5)
    grafo_ponderado.adicionar_aresta(2, 3, 8)
    grafo_ponderado.adicionar_aresta(2, 4, 10)
    grafo_ponderado.adicionar_aresta(3, 4, 2)
    grafo_ponderado.adicionar_aresta(3, 5, 6)
    grafo_ponderado.adicionar_aresta(4, 5, 3)
    grafo_ponderado.adicionar_aresta(4, 6, 7)
    grafo_ponderado.adicionar_aresta(5, 6, 1)
    grafo_ponderado.adicionar_aresta(5, 7, 9)
    grafo_ponderado.adicionar_aresta(6, 7, 4)
    grafo_ponderado.adicionar_aresta(6, 8, 6)
    grafo_ponderado.adicionar_aresta(7, 8, 2)

    arestas = []

    for v in range(9):
        lista_adjacentes = grafo_ponderado.get_lista_adj(v)
        for tupla in lista_adjacentes:
            u = tupla[0]
            peso = tupla[1]
            if(v < u):
                arestas.append((peso, v, u))

    print("\n")
    print("----- GRAFO -----")
    grafo_ponderado.exibir()

    print("\n")
    print("----- Dijkstra: -----")
    distancias, pais = dijkstra(grafo_ponderado, 0)
    print("Distâncias:", distancias)
    print("Pais:", pais)
    print("Caminho do vértice 0 ao 5:", reconstruir_caminho(pais, 5))
    print("Custo:", distancias[5])

    print("\nCaminho do vértice 0 ao 8:", reconstruir_caminho(pais, 8))
    print("Custo:", distancias[8])
    print("")

    print("- Dijkstra origem 5: -")
    distancias3, pais3 = dijkstra(grafo_ponderado, 5)
    print("Distâncias:", distancias3)
    print("Pais:", pais3)
    print("Caminho do vértice 5 ao 0:", reconstruir_caminho(pais3, 0))

    print("\n")

    print("----- Prim: -----")
    print("(u, v) -> (peso)")
    print("")
    mst_prim, custo_prim, ordem_vertices = prim(grafo_ponderado, 0)
    print("Prim origem 0:")
    print("Arestas selecionadas:")
    for u, v, peso in mst_prim:
        print(f"({u}, {v}) -> ({peso})")
    print("CUSTO:", custo_prim)
    print("ORDEM DOS VÉRTICES:", ordem_vertices)
    
    mst_prim2, custo_prim2, ordem_vertices2 = prim(grafo_ponderado, 6)
    print("\nPrim origem 6:")
    print("Arestas selecionadas:")
    for u, v, peso in mst_prim2:
        print(f"({u}, {v}) -> ({peso})")
    print("CUSTO:", custo_prim2)
    print("ORDEM DOS VÉRTICES:", ordem_vertices2)

    print("\n")

    print("----- Kruskal: -----")
    print("(u, v) -> (peso)")
    mst_kruskal, custo_kruskal, descartadas = kruskal(9, arestas)
    print("\nArestas ordenadas por peso:")
    for peso, v, u in arestas:
        print(f"({v}, {u}) -> ({peso})")

    print("\nArestas selecionadas:")
    for u, v, peso in mst_kruskal:
        print(f"({u}, {v}) -> ({peso})")

    print("\nArestas descartadas:")
    for u, v, peso in descartadas:
        print(f"({u}, {v}) -> ({peso})")

    print(f"\nCusto total: {custo_kruskal}")