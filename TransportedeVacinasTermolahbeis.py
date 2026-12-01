import heapq
import networkx as nx
import matplotlib.pyplot as pyp

x, y = 6, 4

vertices = [
    'CD', 'P1', 'P2', 'P3', 'P4', 'P5', 'HR'
]

arestas = [
    #CD
    ('CD', 'P1', x+2), ('CD', 'P2', y+4),
    #Polos intermediários
    ('P1', 'P2', 2), ('P1', 'P3', x+y), ('P2', 'P3', 3), ('P2', 'P4', y+5), ('P3', 'P4', 4), ('P3', 'P5', x+3), ('P4', 'HR', 6), ('P5', 'HR', y+1)
]

grafo = {v: {} for v in vertices}
for origem, destino, peso in arestas:
    grafo[origem][destino] = peso

def dijkstra(grafo, inicio):
    distancias = {no: float('inf') for no in grafo}
    predecessores = {no: None for no in grafo}
    distancias[inicio] = 0
    fila = [(0, inicio)]
    fechados = set()
    passo = 0

    print(f"\n{'Passo':<6} | {'Fechado':<7} | {'Fila/Abertos':<24} | {'Vetor d[v]':<45} | {'Vetor pi[v]'}")
    print("-" * 125)
    abertos = sorted([(d, v) for d, v in set(fila) if v not in fechados and d == distancias[v]])
    print(f"{passo:<6} | {'-':<7} | {str(abertos):<24} | {str(distancias):<45} | {predecessores}")

    while fila:
        distancia_atual, noh_atual = heapq.heappop(fila)
        if distancia_atual > distancias[noh_atual] or noh_atual in fechados:
            continue

        fechados.add(noh_atual)
        passo += 1

        for vizinho, peso in grafo[noh_atual].items():
            distancia = distancia_atual + peso
            if distancia < distancias[vizinho]:
                distancias[vizinho] = distancia
                predecessores[vizinho] = noh_atual
                heapq.heappush(fila, (distancia, vizinho))

        abertos = sorted([(d, v) for d, v in set(fila) if v not in fechados and d == distancias[v]])
        print(f"{passo:<6} | {noh_atual:<7} | {str(abertos):<24} | {str(distancias):<45} | {predecessores}")
    
    print("-" * 125 + "\n")    
    return distancias, predecessores

def reconstruir_caminho(predecessores, inicio, destino):
    caminho = []
    atual = destino
    while atual is not None:
        caminho.append(atual)
        atual = predecessores[atual]
    caminho.reverse()
    return caminho if caminho[0] == inicio else []

resultado, predecessores = dijkstra(grafo, 'CD')
caminho_minimo = reconstruir_caminho(predecessores, 'CD', 'HR')

print("Caminhos mais curtos partindo de CD:", resultado)
print("Caminho mínimo encontrado:", " -> ".join(caminho_minimo))
print("Menor caminho até HR:", resultado['HR'])

G = nx.DiGraph()
for origem, destino, peso in arestas:
    G.add_edge(origem, destino, weight=peso)

pos = {
    'CD': (0, 0),
    'P1': (1, 1.3), 'P2': (1, -1.3),
    'P3': (2, 0.7),
    'P4': (3, 1.3), 'P5': (3, -1.3),
    'HR': (4, 0),
}

nx.draw(G, pos, with_labels=True, node_size=1500, node_color="lightblue", arrowsize=20)
labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels, label_pos = 0.3)
pyp.savefig("grafoo.png")
pyp.show()