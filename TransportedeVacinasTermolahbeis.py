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
    distancias[inicio] = 0
    fila = [(0, inicio)]

    while fila:
        distancia_atual, noh_atual = heapq.heappop(fila)
        if distancia_atual > distancias[noh_atual]:
            continue
        for vizinho, peso in grafo[noh_atual].items():
            distancia = distancia_atual + peso
            if distancia < distancias[vizinho]:
                distancias[vizinho] = distancia
                heapq.heappush(fila, (distancia, vizinho))
    return distancias

resultado = dijkstra(grafo, 'CD')
print("Caminhos mais curtos partindo do CD:", resultado)
print("Menor caminho até o HR:", resultado['HR'])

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



