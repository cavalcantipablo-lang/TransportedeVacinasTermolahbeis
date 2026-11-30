import heapq
import re

while True:
    cpf = input("Digite o seu CPF (111.222.333-44): ").strip()
    if re.fullmatch(r"\d{3}\.\d{3}\.\d{3}-\d{2}", cpf):
        break
    print("CPF inválido! Tente novamente usando 111.222.333-44.")
print("CPF registrado:", cpf)
x, y = int(cpf[-2]), int(cpf[-1])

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