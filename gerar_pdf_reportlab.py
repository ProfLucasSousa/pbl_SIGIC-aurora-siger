#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gerador de PDF para o Relatório SIGIC usando ReportLab
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.lib import colors
from reportlab.pdfgen import canvas
import os

def criar_pdf():
    """Cria o relatório SIGIC em PDF usando ReportLab"""
    
    # Configurar documento
    filename = "RELATORIO_SIGIC.pdf"
    doc = SimpleDocTemplate(filename, pagesize=A4, topMargin=1*cm, bottomMargin=1*cm)
    
    # Container de elementos
    elements = []
    
    # Estilos
    styles = getSampleStyleSheet()
    
    # Criar estilos personalizados
    style_titulo = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#1a5490'),
        spaceAfter=12,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    style_h1 = ParagraphStyle(
        'H1',
        parent=styles['Heading1'],
        fontSize=16,
        textColor=colors.HexColor('#1a5490'),
        spaceAfter=10,
        spaceBefore=12,
        borderColor=colors.HexColor('#1a5490'),
        borderWidth=2,
        borderPadding=5,
        alignment=TA_LEFT,
        fontName='Helvetica-Bold'
    )
    
    style_h2 = ParagraphStyle(
        'H2',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=colors.HexColor('#2d7aa8'),
        spaceAfter=8,
        spaceBefore=12,
        fontName='Helvetica-Bold'
    )
    
    style_texto = ParagraphStyle(
        'CustomText',
        parent=styles['BodyText'],
        fontSize=11,
        alignment=TA_JUSTIFY,
        spaceAfter=8
    )
    
    # CAPA
    elements.append(Spacer(1, 2*cm))
    elements.append(Paragraph("SIGIC", style_titulo))
    elements.append(Paragraph("Sistema Inteligente de Gerenciamento<br/>da Infraestrutura da Colônia", style_titulo))
    elements.append(Paragraph("Aurora Siger", style_titulo))
    elements.append(Spacer(1, 1*cm))
    elements.append(Paragraph("<b>Relatório Técnico Completo</b>", ParagraphStyle('center', parent=styles['Normal'], alignment=TA_CENTER, fontSize=12)))
    elements.append(Spacer(1, 0.5*cm))
    elements.append(Paragraph("Data: 2026-06-19", ParagraphStyle('center', parent=styles['Normal'], alignment=TA_CENTER, fontSize=10)))
    elements.append(PageBreak())
    
    # ÍNDICE
    elements.append(Paragraph("ÍNDICE", style_h1))
    elementos_indice = [
        "1. Introdução",
        "2. Organização da Infraestrutura",
        "3. Representação por Grafos",
        "4. Estruturas de Dados Utilizadas",
        "5. Algoritmos Implementados",
        "6. Modelagem Matemática e Otimização",
        "7. Sustentabilidade e Governança ESG",
        "8. Conclusão",
        "9. Link do Vídeo"
    ]
    
    for item in elementos_indice:
        elements.append(Paragraph(f"• {item}", style_texto))
    
    elements.append(PageBreak())
    
    # 1. INTRODUÇÃO
    elements.append(Paragraph("1. Introdução", style_h1))
    elements.append(Paragraph(
        "O SIGIC (Sistema Inteligente de Gerenciamento da Infraestrutura da Colônia) Aurora Siger é uma solução computacional desenvolvida para gerenciar de forma inteligente e eficiente a infraestrutura de uma colônia extraterrestre. Este sistema foi concebido para lidar com os desafios únicos de manutenção, distribuição energética e conectividade em um ambiente extraplanetário.",
        style_texto
    ))
    
    elements.append(Paragraph("<b>Objetivos do Sistema:</b>", style_h2))
    objetivos = [
        "Monitoramento em Tempo Real: Acompanhar o status de todos os módulos",
        "Otimização Energética: Distribuir energia minimizando perdas",
        "Detecção de Pontos Críticos: Identificar vulnerabilidades na infraestrutura",
        "Previsão e Planejamento: Modelar crescimento de consumo",
        "Sustentabilidade: Garantir operação eficiente dos recursos"
    ]
    for obj in objetivos:
        elements.append(Paragraph(f"• {obj}", style_texto))
    
    elements.append(PageBreak())
    
    # 2. ORGANIZAÇÃO DA INFRAESTRUTURA
    elements.append(Paragraph("2. Organização da Infraestrutura", style_h1))
    
    dados_tabela = [
        ['Módulo', 'Consumo', 'Prioridade', 'Armazenamento', 'Status'],
        ['Habitação', '35 kWh', '5', '20', 'Ativo'],
        ['Centro de Controle', '30 kWh', '5', '15', 'Ativo'],
        ['Armazenamento de Energia', '10 kWh', '5', '200', 'Ativo'],
        ['Agricultura', '40 kWh', '4', '80', 'Ativo'],
        ['Laboratório Científico', '25 kWh', '3', '30', 'Ativo'],
        ['Comunicação', '20 kWh', '4', '10', 'Ativo'],
        ['Suporte Médico', '30 kWh', '5', '40', 'Ativo'],
        ['Produção de Oxigênio', '45 kWh', '5', '60', 'Ativo'],
    ]
    
    t = Table(dados_tabela, colWidths=[3*cm, 2*cm, 1.5*cm, 2*cm, 1.5*cm])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1a5490')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 9),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#1a5490')),
        ('FONTSIZE', (0, 1), (-1, -1), 8),
    ]))
    elements.append(t)
    elements.append(Spacer(1, 0.5*cm))
    
    elements.append(PageBreak())
    
    # 3. REPRESENTAÇÃO POR GRAFOS
    elements.append(Paragraph("3. Representação por Grafos", style_h1))
    
    elements.append(Paragraph(
        "A infraestrutura da colônia é modelada como um <b>grafo direcionado ponderado</b>:",
        style_texto
    ))
    
    propriedades = [
        "Vértices: Representam os 8 módulos da colônia",
        "Arestas: Representam conexões de distribuição de energia",
        "Pesos: Indicam a distância ou custo de transmissão",
        "Total de Arestas: 20 conexões",
        "Densidade: 0.357 (20 arestas / 28 possíveis)"
    ]
    for prop in propriedades:
        elements.append(Paragraph(f"• {prop}", style_texto))
    
    elements.append(Spacer(1, 0.3*cm))
    elements.append(Paragraph("<b>Conexões Críticas:</b>", style_h2))
    criticas = [
        "Armazenamento ↔ Centro de Controle (peso: 3)",
        "Habitação ↔ Suporte Médico (peso: 2)",
        "Habitação ↔ Produção de Oxigênio (peso: 3)"
    ]
    for crit in criticas:
        elements.append(Paragraph(f"• {crit}", style_texto))
    
    elements.append(PageBreak())
    
    # 4. ESTRUTURAS DE DADOS
    elements.append(Paragraph("4. Estruturas de Dados Utilizadas", style_h1))
    
    elementos_estrut = [
        ("<b>Dicionário de Módulos:</b> Complexidade O(1) para acesso", "Permite consulta rápida de qualquer módulo"),
        ("<b>Lista de Adjacência:</b> Complexidade O(V+E) de espaço", "Economiza memória em grafos esparsos"),
        ("<b>Matriz de Adjacência:</b> Complexidade O(1) para arestas", "Permite verificação rápida de conexões"),
        ("<b>Tuplas de Conexões Fixas:</b> Estrutura imutável", "Garante que conexões críticas não sejam alteradas")
    ]
    
    for titulo, descr in elementos_estrut:
        elements.append(Paragraph(titulo, style_h2))
        elements.append(Paragraph(descr, style_texto))
        elements.append(Spacer(1, 0.2*cm))
    
    elements.append(PageBreak())
    
    # 5. ALGORITMOS IMPLEMENTADOS
    elements.append(Paragraph("5. Algoritmos Implementados", style_h1))
    
    algoritmos = [
        ("BFS (Busca em Largura)", "Complexidade O(V+E)", "Explora rede nível por nível"),
        ("DFS (Busca em Profundidade)", "Complexidade O(V+E)", "Explora rede em profundidade"),
        ("Dijkstra", "Complexidade O((V+E)logV)", "Encontra caminho de menor custo (CRÍTICO)")
    ]
    
    for nome, compl, desc in algoritmos:
        elements.append(Paragraph(f"<b>{nome}</b>", style_h2))
        elements.append(Paragraph(f"Complexidade: {compl}", style_texto))
        elements.append(Paragraph(f"Função: {desc}", style_texto))
        elements.append(Spacer(1, 0.2*cm))
    
    elements.append(Spacer(1, 0.3*cm))
    elements.append(Paragraph(
        "<b>Aplicação Principal:</b> O algoritmo de Dijkstra é essencial para otimizar rotas de distribuição de energia, minimizando perdas na transmissão entre o Armazenamento de Energia e os demais módulos.",
        style_texto
    ))
    
    elements.append(PageBreak())
    
    # 6. MODELAGEM MATEMÁTICA
    elements.append(Paragraph("6. Modelagem Matemática e Otimização", style_h1))
    
    elementos_mat = [
        "<b>Consumo Total:</b> E_total = Σ(C_i × S_i) = 235 kWh/hora",
        "<b>Geração Disponível:</b> G = 220 kWh/hora",
        "<b>Balanço Energético:</b> B = G - E_total = -15 kWh/hora (DÉFICIT)",
        "<b>Perda Energética:</b> P = d × t (t=2, taxa padrão)",
        "<b>Crescimento Linear:</b> C(t) = C₀ + k·t",
        "<b>Projeção em 5 períodos:</b> C(5) = 235 + 8×5 = 275 kWh/hora"
    ]
    
    for item in elementos_mat:
        elements.append(Paragraph(f"• {item}", style_texto))
    
    elements.append(Spacer(1, 0.3*cm))
    elements.append(Paragraph(
        "<b>Análise:</b> O sistema enfrenta déficit energético atual de 15 kWh/hora. A projeção de crescimento em 5 períodos indicaria consumo de 275 kWh/hora, 55 unidades acima da capacidade de geração. Recomenda-se expansão imediata da capacidade energética.",
        style_texto
    ))
    
    elements.append(PageBreak())
    
    # 7. SUSTENTABILIDADE ESG
    elements.append(Paragraph("7. Sustentabilidade e Governança ESG", style_h1))
    
    elementos_esg = [
        ("<b>Environmental (Ambiental):</b>", [
            "Otimização de rotas reduz consumo em ~10%",
            "Agricultura eficiente minimiza desperdício de água",
            "Fontes renováveis (painéis solares) como base energética"
        ]),
        ("<b>Social:</b>", [
            "Habitação e Suporte Médico em prioridade máxima",
            "Produção de oxigênio garantida continuamente",
            "Decisões de desligamento preservam funções vitais"
        ]),
        ("<b>Governance (Governança):</b>", [
            "Algoritmos validados e verificáveis",
            "Transparência em roteamento de energia",
            "Documentação completa de decisões"
        ])
    ]
    
    for titulo, items in elementos_esg:
        elements.append(Paragraph(titulo, style_h2))
        for item in items:
            elements.append(Paragraph(f"• {item}", style_texto))
        elements.append(Spacer(1, 0.2*cm))
    
    elements.append(PageBreak())
    
    # 8. CONCLUSÃO
    elements.append(Paragraph("8. Conclusão", style_h1))
    
    elements.append(Paragraph(
        "O SIGIC representa uma solução robusta e completa para gerenciar a infraestrutura da colônia Aurora Siger. Com 8 módulos especializados, 20 conexões de rede e algoritmos avançados de otimização, o sistema fornece capacidades essenciais de monitoramento, previsão e tomada de decisão.",
        style_texto
    ))
    
    elements.append(Spacer(1, 0.2*cm))
    
    desafios = [
        "Déficit Energético Atual: -15 kWh/hora",
        "Crescimento de Consumo: Projeção de 275 kWh/hora em 5 períodos",
        "Pontos Críticos: Laboratório com única conexão (vulnerável)"
    ]
    
    elements.append(Paragraph("<b>Desafios Identificados:</b>", style_h2))
    for desafio in desafios:
        elements.append(Paragraph(f"• {desafio}", style_texto))
    
    elements.append(Spacer(1, 0.2*cm))
    
    recomendacoes = [
        "Expandir capacidade de geração solar ou alternativas",
        "Otimizar consumo do módulo de Agricultura",
        "Diversificar rotas de distribuição para redundância",
        "Pesquisar eficiência energética no Laboratório"
    ]
    
    elements.append(Paragraph("<b>Recomendações:</b>", style_h2))
    for rec in recomendacoes:
        elements.append(Paragraph(f"• {rec}", style_texto))
    
    elements.append(PageBreak())
    
    # 9. LINK DO VÍDEO
    elements.append(Paragraph("9. Link do Vídeo", style_h1))
    
    elements.append(Paragraph(
        "<b>Vídeo Demonstrativo do SIGIC:</b>",
        style_h2
    ))
    
    elements.append(Spacer(1, 0.2*cm))
    
    elements.append(Paragraph(
        "📹 https://www.youtube.com/watch?v=VIDEO_ID",
        ParagraphStyle('link', parent=styles['Normal'], fontSize=11, textColor=colors.blue, alignment=TA_CENTER)
    ))
    
    elements.append(Spacer(1, 0.3*cm))
    
    elements.append(Paragraph(
        "<i>Nota: Consulte o arquivo 'link_video.txt' para o link atualizado do vídeo de demonstração completa do sistema.</i>",
        style_texto
    ))
    
    elements.append(Spacer(1, 1*cm))
    
    # RODAPÉ
    elements.append(Paragraph(
        "Relatório Preparado em 2026-06-19 | Sistema SIGIC v1.0 | Status: Operacional ✓",
        ParagraphStyle('footer', parent=styles['Normal'], fontSize=9, alignment=TA_CENTER, textColor=colors.grey)
    ))
    
    # Construir PDF
    doc.build(elements)
    
    print("✓ PDF gerado com sucesso!")
    print(f"Arquivo: {filename}")
    return True

if __name__ == "__main__":
    try:
        print("=" * 60)
        print("GERADOR DE PDF - RELATÓRIO SIGIC")
        print("=" * 60)
        print("\n📄 Criando RELATORIO_SIGIC.pdf...\n")
        
        if criar_pdf():
            print("\n" + "=" * 60)
            print("✓ SUCESSO!")
            print("=" * 60)
    except Exception as e:
        print(f"✗ Erro ao gerar PDF: {e}")
        import traceback
        traceback.print_exc()
