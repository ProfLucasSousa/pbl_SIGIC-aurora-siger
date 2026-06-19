# SIGIC - Sistema Inteligente de Gerenciamento da Infraestrutura da Colônia
# Aurora Siger
# 
# Este sistema gerencia a infraestrutura de uma colônia extraterrestre, incluindo:
# - Monitoramento de módulos e sua energia
# - Cálculo de rotas otimizadas para distribuição de energia
# - Simulação e previsão de consumo energético
# - Análise de conectividade da rede

import heapq

# Dicionário com os dados de cada módulo da colônia
# Cada módulo possui: consumo (energia/hora), prioridade, capacidade de armazenamento,
# tipo de comunicação e status operacional
modulos = {
    "Habitação": {
        "consumo": 35,
        "prioridade": 5,
        "armazenamento": 20,
        "comunicacao": "alta",
        "status": "ativo"
    },
    "Centro de Controle": {
        "consumo": 30,
        "prioridade": 5,
        "armazenamento": 15,
        "comunicacao": "alta",
        "status": "ativo"
    },
    "Armazenamento de Energia": {
        "consumo": 10,
        "prioridade": 5,
        "armazenamento": 200,
        "comunicacao": "media",
        "status": "ativo"
    },
    "Agricultura": {
        "consumo": 40,
        "prioridade": 4,
        "armazenamento": 80,
        "comunicacao": "media",
        "status": "ativo"
    },
    "Laboratório Científico": {
        "consumo": 25,
        "prioridade": 3,
        "armazenamento": 30,
        "comunicacao": "media",
        "status": "ativo"
    },
    "Comunicação": {
        "consumo": 20,
        "prioridade": 4,
        "armazenamento": 10,
        "comunicacao": "alta",
        "status": "ativo"
    },
    "Suporte Médico": {
        "consumo": 30,
        "prioridade": 5,
        "armazenamento": 40,
        "comunicacao": "alta",
        "status": "ativo"
    },
    "Produção de Oxigênio": {
        "consumo": 45,
        "prioridade": 5,
        "armazenamento": 60,
        "comunicacao": "alta",
        "status": "ativo"
    }
}

# ESTRUTURA DE CONECTIVIDADE DA REDE
# Grafo com lista de adjacência representando as conexões entre módulos
# Cada tupla (módulo conectado, peso da conexão) indica o custo/distância da transmissão de energia
grafo = {
    "Armazenamento de Energia": [
        ("Habitação", 4),
        ("Centro de Controle", 3),
        ("Agricultura", 6)
    ],
    "Habitação": [
        ("Suporte Médico", 2),
        ("Produção de Oxigênio", 3)
    ],
    "Centro de Controle": [
        ("Comunicação", 2),
        ("Laboratório Científico", 5)
    ],
    "Agricultura": [
        ("Produção de Oxigênio", 4),
        ("Laboratório Científico", 6)
    ],
    "Laboratório Científico": [
        ("Comunicação", 3)
    ],
    "Comunicação": [
        ("Centro de Controle", 2)
    ],
    "Suporte Médico": [
        ("Habitação", 2)
    ],
    "Produção de Oxigênio": [
        ("Habitação", 3),
        ("Agricultura", 4)
    ]
}

modulos_lista = list(modulos.keys())

# MATRIZ DE ADJACÊNCIA
# Representação em matriz da conectividade entre módulos
# Facilita cálculos de teoria de grafos e análise de conectividade
# Valores 0 indicam ausência de conexão direta; valores > 0 indicam o peso da conexão
matriz_adjacencia = [
    [0, 4, 3, 6, 0, 0, 0, 0],
    [4, 0, 0, 0, 0, 0, 2, 3],
    [3, 0, 0, 0, 5, 2, 0, 0],
    [6, 0, 0, 0, 6, 0, 0, 4],
    [0, 0, 5, 6, 0, 3, 0, 0],
    [0, 0, 2, 0, 3, 0, 0, 0],
    [0, 2, 0, 0, 0, 0, 0, 0],
    [0, 3, 0, 4, 0, 0, 0, 0]
]

# Definição de conexões que são fundamentais para o funcionamento da colônia
conexoes_fixas = (
    ("Armazenamento de Energia", "Centro de Controle", 3),
    ("Habitação", "Suporte Médico", 2),
    ("Habitação", "Produção de Oxigênio", 3)
)

# ============ FUNÇÕES DE VISUALIZAÇÃO E CONSULTA ============

def visualizar_rede():
    """Exibe a topologia da rede de módulos mostrando todas as conexões e seus pesos."""
    print("\n===== REDE DA COLÔNIA =====")
    for origem, conexoes in grafo.items():
        print(f"\n{origem}:")
        for destino, peso in conexoes:
            print(f"  -> {destino} | peso: {peso}")


def consultar_modulo():
    """Permite consultar os detalhes (consumo, prioridade, status) de um módulo específico."""
    nome = input("Digite o nome do módulo: ")

    if nome in modulos:
        print("\n===== DADOS DO MÓDULO =====")
        for chave, valor in modulos[nome].items():
            print(f"{chave}: {valor}")
    else:
        print("Módulo não encontrado.")


# ============ ALGORITMOS DE BUSCA EM GRAFOS ============

def bfs(inicio):
    """BFS (Busca em Largura) - Explora a rede nível por nível a partir de um módulo inicial.
    Útil para encontrar o caminho mais curto em grafos não ponderados."""
    visitados = []
    fila = [inicio]

    while fila:
        atual = fila.pop(0)

        if atual not in visitados:
            visitados.append(atual)

            for vizinho, peso in grafo[atual]:
                if vizinho not in visitados:
                    fila.append(vizinho)

    return visitados


def dfs(inicio, visitados=None):
    """DFS (Busca em Profundidade) - Explora a rede em profundidade a partir de um módulo inicial.
    Útil para detectar ciclos e explorar estruturas profundas da rede."""
    if visitados is None:
        visitados = []

    visitados.append(inicio)

    for vizinho, peso in grafo[inicio]:
        if vizinho not in visitados:
            dfs(vizinho, visitados)

    return visitados


def dijkstra(origem, destino):
    """Algoritmo de Dijkstra - Encontra o caminho com menor custo entre dois módulos.
    Essencial para otimizar rotas de distribuição de energia minimizando perdas.
    
    Retorna: (caminho, distância_total)
    """
    # Inicializa distâncias com infinito e rastreia o módulo anterior no caminho
    distancias = {modulo: float("inf") for modulo in grafo}
    anteriores = {modulo: None for modulo in grafo}

    distancias[origem] = 0
    fila = [(0, origem)]  # Fila de prioridade com (distância, módulo)

    # Processa módulos em ordem de distância (processando os mais próximos primeiro)
    while fila:
        distancia_atual, atual = heapq.heappop(fila)

        if atual == destino:
            break

        # Relaxamento das arestas: atualiza distâncias se encontrar caminho melhor
        for vizinho, peso in grafo[atual]:
            nova_distancia = distancia_atual + peso

            if nova_distancia < distancias[vizinho]:
                distancias[vizinho] = nova_distancia
                anteriores[vizinho] = atual
                heapq.heappush(fila, (nova_distancia, vizinho))

    # Reconstrói o caminho do destino até a origem
    caminho = []
    atual = destino

    while atual is not None:
        caminho.insert(0, atual)
        atual = anteriores[atual]

    return caminho, distancias[destino]


# ============ FUNÇÕES DE SIMULAÇÃO ENERGÉTICA ============

def perda_energetica(distancia, taxa_perda=2):
    """Calcula a perda de energia durante a transmissão através da rede.
    Maior distância = maior perda. Taxa padrão: 2 unidades de perda por unidade de distância."""
    return distancia * taxa_perda


def consumo_total():
    """Calcula o consumo total de energia de todos os módulos ativos da colônia."""
    total = 0

    for dados in modulos.values():
        if dados["status"] == "ativo":
            total += dados["consumo"]

    return total


def simular_energia():
    """Simula o estado atual da energia da colônia comparando geração vs consumo.
    Emite alertas se o consumo supera a capacidade de geração."""
    geracao = 220  # Capacidade de geração em unidades de energia
    consumo = consumo_total()
    reserva = modulos["Armazenamento de Energia"]["armazenamento"]

    print("\n===== SIMULAÇÃO ENERGÉTICA =====")
    print(f"Geração disponível: {geracao}")
    print(f"Consumo total: {consumo}")
    print(f"Reserva energética: {reserva}")

    # Análise do balanço energético
    if consumo > geracao:
        print("ALERTA: consumo maior que geração.")
        print("Ação: reduzir módulos de baixa prioridade.")
    elif geracao > consumo:
        print("SUGESTÃO: armazenar energia excedente.")
    else:
        print("Sistema em equilíbrio energético.")


def crescimento_consumo(consumo_inicial, taxa, tempo):
    """Modelo matemático linear de crescimento de consumo.
    Fórmula: C(t) = C₀ + k·t, onde C₀ é consumo inicial, k é taxa de crescimento, t é tempo."""
    return consumo_inicial + taxa * tempo


def simulacao_modelagem():
    """Projeta o consumo futuro de energia usando um modelo linear.
    Permite planejar upgrades de infraestrutura energética."""
    print("\n===== MODELAGEM MATEMÁTICA =====")
    print("Função usada: C(t) = C0 + k.t")
    print("C(t): consumo no tempo")
    print("C0: consumo inicial")
    print("k: taxa de crescimento")
    print("t: tempo")

    # Calcula projeção de consumo para os próximos períodos
    consumo_inicial = consumo_total()
    taxa = 8  # Unidades de energia por período
    tempo = 5  # Períodos futuros

    resultado = crescimento_consumo(consumo_inicial, taxa, tempo)

    print(f"\nConsumo inicial: {consumo_inicial}")
    print(f"Taxa de crescimento: {taxa}")
    print(f"Tempo analisado: {tempo}")
    print(f"Consumo futuro estimado: {resultado}")

    # Avisa se a projeção exceder capacidade de geração
    if resultado > 220:
        print("ALERTA: será necessário otimizar o uso de energia.")
    else:
        print("A infraestrutura permanece dentro do limite energético.")


def detectar_conexoes_criticas():
    """Identifica módulos com pouquíssimas conexões, que são pontos críticos de falha.
    Se estes módulos falharem, podem isolar partes da rede."""
    print("\n===== CONEXÕES CRÍTICAS =====")

    for origem, conexoes in grafo.items():
        if len(conexoes) == 1:
            print(f"{origem} possui apenas uma conexão principal.")
        elif len(conexoes) == 0:
            print(f"{origem} está isolado ou sem saída direta.")


def otimizar_rota_energia():
    """Encontra a rota de energia mais eficiente do armazenamento até um módulo destino.
    Minimiza perdas durante a transmissão."""
    origem = "Armazenamento de Energia"
    destino = input("Digite o destino da energia: ")

    if destino not in grafo:
        print("Destino inválido.")
        return

    # Usa Dijkstra para encontrar o caminho com menor custo
    caminho, distancia = dijkstra(origem, destino)
    perda = perda_energetica(distancia)

    print("\n===== ROTA OTIMIZADA =====")
    print("Origem:", origem)
    print("Destino:", destino)
    print("Caminho:", " -> ".join(caminho))
    print("Custo total:", distancia)
    print("Perda energética estimada:", perda)


def mostrar_matriz():
    """Exibe a representação em matriz da conectividade entre módulos.
    Útil para análise matemática da topologia da rede."""
    print("\n===== MATRIZ DE ADJACÊNCIA =====")
    print("Módulos:")
    for i, nome in enumerate(modulos_lista):
        print(i, "-", nome)

    print("\nMatriz:")
    for linha in matriz_adjacencia:
        print(linha)


# ============ INTERFACE DE MENU INTERATIVA ============

def menu():
    """Menu principal com todas as funcionalidades do sistema SIGIC."""
    while True:
        print("\n===== SIGIC - AURORA SIGER =====")
        print("1 - Visualizar rede da colônia")
        print("2 - Consultar módulo")
        print("3 - Executar BFS")
        print("4 - Executar DFS")
        print("5 - Calcular caminho mínimo com Dijkstra")
        print("6 - Simular energia da colônia")
        print("7 - Modelagem matemática")
        print("8 - Detectar conexões críticas")
        print("9 - Ver matriz de adjacência")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            visualizar_rede()

        elif opcao == "2":
            consultar_modulo()

        elif opcao == "3":
            inicio = input("Digite o módulo inicial: ")
            if inicio in grafo:
                print("BFS:", bfs(inicio))
            else:
                print("Módulo inválido.")

        elif opcao == "4":
            inicio = input("Digite o módulo inicial: ")
            if inicio in grafo:
                print("DFS:", dfs(inicio))
            else:
                print("Módulo inválido.")

        elif opcao == "5":
            otimizar_rota_energia()

        elif opcao == "6":
            simular_energia()

        elif opcao == "7":
            simulacao_modelagem()

        elif opcao == "8":
            detectar_conexoes_criticas()

        elif opcao == "9":
            mostrar_matriz()

        elif opcao == "0":
            print("Encerrando o SIGIC...")
            break

        else:
            print("Opção inválida.")


# ============ PONTO DE ENTRADA DO PROGRAMA ============
if __name__ == "__main__":
    """Inicia o Sistema Inteligente de Gerenciamento da Infraestrutura da Colônia."""
    menu()