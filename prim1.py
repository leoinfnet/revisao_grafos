import heapq
import random
import networkx as nx
import matplotlib.pyplot as plt
def desenhar_mst(grafo, mst_arestas, titulo="Grafo com MST (Prim)"):
    """
    Usa NetworkX + Matplotlib apenas para DESENHAR:
    - Todos os vértices e arestas do grafo
    - Destaque nas arestas que pertencem à MST
    """

    # Converte o grafo para NetworkX
    G = nx.Graph()
    for origem in grafo:
        for destino, peso in grafo[origem]:
            G.add_edge(origem, destino, weight=peso)

    # Layout dos nós
    posicoes = nx.spring_layout(G, seed=42)

    plt.figure(figsize=(10, 6))

    # Desenha nós
    nx.draw_networkx_nodes(G, posicoes, node_color="lightgray", node_size=900)

    # Todas as arestas "normais"
    nx.draw_networkx_edges(G, posicoes, edge_color="gray", width=1.5)

    # Rótulos dos nós
    nx.draw_networkx_labels(G, posicoes, font_size=12, font_weight="bold")

    # Pesos nas arestas
    pesos = nx.get_edge_attributes(G, "weight")
    nx.draw_networkx_edge_labels(G, posicoes, edge_labels=pesos)

    # Destaque para as arestas da MST
    if mst_arestas:
        arestas_mst = [(origem, destino) for origem, destino, _ in mst_arestas]
        nx.draw_networkx_edges(
            G,
            posicoes,
            edgelist=arestas_mst,
            width=4,
            edge_color="green"
        )

    plt.title(titulo)
    plt.axis("off")
    plt.show()

graph = {
    "A": [("B", 4), ("C", 2)],
    "B": [("A", 4), ("C", 1), ("D", 5)],
    "C": [("A", 2), ("B", 1), ("D", 8), ("E", 10)],
    "D": [("B", 5), ("C", 8), ("E", 2), ("Z", 6)],
    "E": [("C", 10), ("D", 2), ("Z", 3)],
    "Z": [("D", 6), ("E", 3)]
}
def gerar_grafo_aleatorio(num_vertices, num_arestas, peso_min=1, peso_max=10):
    """
    Gera um grafo não dirigido, conectado, com pesos positivos.

    - num_vertices: quantidade de vértices (A, B, C, ...)
    - num_arestas: quantidade total de arestas (>= num_vertices - 1)
    - peso_min, peso_max: intervalo dos pesos das arestas
    """
    if num_vertices < 2:
        raise ValueError("Precisa de pelo menos 2 vértices.")

    max_arestas = num_vertices * (num_vertices - 1) // 2
    if num_arestas < num_vertices - 1:
        raise ValueError("Para garantir conectividade, num_arestas >= num_vertices - 1.")
    if num_arestas > max_arestas:
        raise ValueError("num_arestas é maior que o máximo possível para grafo simples.")

    # Nomes dos vértices: A, B, C, ...
    vertices = [chr(ord("A") + i) for i in range(num_vertices)]
    grafo = {v: [] for v in vertices}

    # Passo 1: criar uma árvore aleatória (spanning tree) para garantir conectividade
    restantes = vertices[1:]  # já considero o primeiro como raiz
    random.shuffle(restantes)
    conectados = [vertices[0]]
    arestas_adicionadas = set()

    while restantes:
        v = restantes.pop()
        u = random.choice(conectados)
        peso = random.randint(peso_min, peso_max)
        grafo[u].append((v, peso))
        grafo[v].append((u, peso))
        arestas_adicionadas.add(tuple(sorted((u, v))))
        conectados.append(v)

    # Passo 2: adicionar arestas extras até atingir num_arestas
    while len(arestas_adicionadas) < num_arestas:
        u, v = random.sample(vertices, 2)
        uv = tuple(sorted((u, v)))
        if uv in arestas_adicionadas:
            continue
        peso = random.randint(peso_min, peso_max)
        grafo[u].append((v, peso))
        grafo[v].append((u, peso))
        arestas_adicionadas.add(uv)

    return grafo

def prim(graph,start):
    visited = set([start])
    pq = []
    # comeca enfileirando todas as arestas que saem de start.
    for v,w in graph[start]:
        heapq.heappush(pq, (w,start ,v))
    mst_edges  = []
    total = 0
    while pq and len(visited) < len(graph):
        w, u, v = heapq.heappop(pq);
        if v in visited:
            continue
        #Escolhemos a areas para MST
        visited.add(v)
        mst_edges.append((u,w, v))
        total += w

        #Adicionamos novas areas que saem do novo no
        for to, wt in graph[v]:
            if to not in visited:
                heapq.heappush(pq, (wt,v,to))
    if len(visited) != len(graph): # Grafo não conexo
        return None, None
    return mst_edges, total

if __name__ == "__main__":
    mst, total = prim(graph, "A")
    print("Arestas da MST (PRIM a partir de A)")
    for u,v,w in mst:
        print(f"{u} - {v} (custo {w})")
    print("\n Custo total da MST", total)

    print("\n== Exemplo com grafo aleatório ==")
    random_graph = gerar_grafo_aleatorio(num_vertices=6, num_arestas=7, peso_min=1, peso_max=10)
    for u, vizinhos in random_graph.items():
        print(u, ":", vizinhos)
    mst, total = prim(random_graph, "A")
    desenhar_mst(graph, mst_arestas=mst)