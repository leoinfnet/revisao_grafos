import heapq
import random
import networkx as nx
import matplotlib.pyplot as plt
graph = {
    "A": [("B", 4), ("C",2)],
    "B": [("A", 4), ("C",1), ("D",5)],
    "C": [("A",2 ), ("B",1), ("D",8), ("E",10)],
    "D": [("B", 5), ("C",8), ("E",2), ("Z",6)],
    "E": [("C", 10), ("D",2), ("Z",3)],
    "Z": [("D", 6), ("E",3)],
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

def desenhar_grafo_e_caminho(grafo, caminho_minimo):
    """
    Apenas desenha o grafo e destaca o caminho mínimo informado.
    NÃO calcula Dijkstra. NÃO usa networkx para nada além de desenhar.
    """

    # Converte grafo para NetworkX
    G = nx.Graph()
    for origem in grafo:
        for destino, peso in grafo[origem]:
            G.add_edge(origem, destino, weight=peso)

    # Layout bonito
    pos = nx.spring_layout(G, seed=42)

    plt.figure(figsize=(10, 6))

    # Nós normais
    nx.draw_networkx_nodes(G, pos, node_color="lightgray", node_size=900)

    # Arestas normais
    nx.draw_networkx_edges(G, pos, width=1.5, edge_color="gray")

    # Rótulos dos nós
    nx.draw_networkx_labels(G, pos, font_size=12, font_weight="bold")

    # Pesos das arestas
    pesos = nx.get_edge_attributes(G, "weight")
    nx.draw_networkx_edge_labels(G, pos, edge_labels=pesos)

    # Destacar caminho mínimo
    if caminho_minimo and len(caminho_minimo) > 1:
        arestas_caminho = list(zip(caminho_minimo, caminho_minimo[1:]))

        nx.draw_networkx_edges(
            G,
            pos,
            edgelist=arestas_caminho,
            width=4,
            edge_color="red"
        )

    plt.title("Grafo e Caminho Mínimo (resultado do seu Dijkstra)")
    plt.axis("off")
    plt.show()


def dijkstra(graph, start):
    # Distancia minima conhecida até cada nó
    dist = {v: float("inf") for v in graph}
    dist[start] = 0

    #para reconstruir o caminho depois
    prev = {v: None for v in graph}

    # fila de prioridades (distancia , no)
    pq = [(0,start)]

    while pq:
        d, u = heapq.heappop(pq)

        #se já temos algo melhor pula
        if d > dist[u]:
            continue
        # relaxa arestas (u -> v)
        for v, w in graph[u]:
            nd =  d + w
            if nd < dist[v]:
                dist[v] = nd
                prev[v] = u
                heapq.heappush(pq, (nd, v))
    return dist,prev
def recontruir_caminho(prev,start,target):
    caminho = []
    atual = target
    while atual is not None:
        caminho.append(atual)
        atual = prev[atual]
    caminho.reverse()
    if caminho[0] != start:
        return None # Grafo não conectado
    return caminho
def com_grafo_normal(start,destino):
    dist, prev = dijkstra(graph, "A")
    caminho_A_DESTINO = recontruir_caminho(prev,start,destino)
    print("Distancia minimas a partir de A:")
    for cidade, d in dist.items():
        print(f"A- > {cidade} : {d}")
    print("\n Menor Caminho de A ate Z:")
    print(" ->".join(caminho_A_DESTINO), " (custo: ", dist["Z"], ")")
    desenhar_grafo_e_caminho(graph, caminho_A_DESTINO)

def com_grafo_aleatorio():
    random_graph = gerar_grafo_aleatorio(
        num_vertices=6,
        num_arestas=7,
        peso_min=1,
        peso_max=10
    )

    print("== Grafo aleatório gerado ==")
    for vertice, vizinhos in random_graph.items():
        print(vertice, "->", vizinhos)

    # Definir origem e destino válidos
    vertices = sorted(random_graph.keys())
    origem = vertices[0]  # normalmente "A"
    destino = vertices[-1]  # último vértice, ex: "F"

    print(f"\nCalculando Dijkstra de {origem} até {destino}...\n")

    # Rodar seu Dijkstra
    distancias_r, antecessores_r = dijkstra(random_graph, origem)

    # Reconstruir caminho (sabemos que existe porque o grafo é conectado)
    caminho_origem_destino = recontruir_caminho(antecessores_r, origem, destino)

    print("Caminho mínimo encontrado:")
    print(" -> ".join(caminho_origem_destino))
    print("Custo total:", distancias_r[destino])
    desenhar_grafo_e_caminho(random_graph, caminho_origem_destino)
if __name__ == "__main__":
    #com_grafo_normal("A","Z")
   com_grafo_aleatorio()