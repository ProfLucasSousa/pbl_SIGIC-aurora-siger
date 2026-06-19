# SIGIC - Sistema Inteligente de Gerenciamento da Infraestrutura da Colônia

## Descrição

Este projeto representa computacionalmente a infraestrutura da colônia Aurora Siger.

O sistema utiliza grafos, estruturas de dados, algoritmos de busca e caminho mínimo, modelagem matemática e simulação energética para auxiliar na organização e otimização da base marciana.

## Funcionalidades

- Visualizar a rede da colônia
- Consultar módulos
- Executar BFS
- Executar DFS
- Calcular caminho mínimo com Dijkstra
- Simular consumo e geração de energia
- Detectar conexões críticas
- Visualizar matriz de adjacência
- Aplicar modelagem matemática do consumo energético

## Estruturas utilizadas

- Listas
- Matrizes
- Tuplas
- Dicionários
- Lista de adjacência

## Algoritmos utilizados

- BFS
- DFS
- Dijkstra

## Diagrama da Rede da Colônia

```mermaid
graph TD

A[Armazenamento de Energia]
B[Habitação]
C[Centro de Controle]
D[Agricultura]
E[Laboratório Científico]
F[Comunicação]
G[Suporte Médico]
H[Produção de Oxigênio]

A -->|4| B
A -->|3| C
A -->|6| D

B -->|2| G
B -->|3| H

C -->|2| F
C -->|5| E

D -->|4| H
D -->|6| E

E -->|3| F

F -->|2| C

G -->|2| B

H -->|3| B
H -->|4| D
```

## Como executar

```bash
python -X utf8 src/main.py
```

## Exemplo de uso

Entrada:

```txt
5
Suporte Médico
```

Saída esperada:

```txt
Origem: Armazenamento de Energia
Destino: Suporte Médico
Caminho: Armazenamento de Energia -> Habitação -> Suporte Médico
Custo total: 6
Perda energética estimada: 12
```

## Modelagem matemática

Foi usada a função:

```txt
C(t) = C0 + k.t
```

Ela representa o crescimento do consumo energético da colônia ao longo do tempo.

## Objetivo

O objetivo do sistema é melhorar a eficiência da infraestrutura da colônia, reduzindo desperdícios, priorizando sistemas críticos e otimizando rotas de energia.
