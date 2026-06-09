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
