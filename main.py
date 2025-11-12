"""
Otimização no Futuro do Trabalho — Problema do Portfólio
Implementação do Problema da Mochila 0/1 (0/1 Knapsack Problem)

Este módulo implementa quatro estratégias diferentes para resolver o problema
de otimização de portfólio de projetos:
1. Estratégia Gulosa (Greedy)
2. Solução Recursiva Pura
3. Programação Dinâmica Top-Down (Memoização)
4. Programação Dinâmica Bottom-Up (Iterativa)

Contexto: Uma empresa de consultoria possui uma capacidade limitada de
Horas-Especialista e precisa selecionar um conjunto de projetos que maximize
o valor total (lucro/impacto) sem exceder a capacidade disponível.

Dados de Exemplo (do enunciado):
- Capacidade Máxima: C = 10 horas-especialista
- Projeto A: V=12, E=4
- Projeto B: V=10, E=3
- Projeto C: V=7, E=2
- Projeto D: V=4, E=3
"""

from typing import List, Dict, Tuple, Optional


# ============================================================================
# DEFINIÇÃO DE ESTRUTURAS DE DADOS
# ============================================================================

class Projeto:
    """Representa um projeto com seu valor e custo em horas-especialista."""
    
    def __init__(self, nome: str, valor: int, horas: int):
        """
        Inicializa um projeto.
        
        Args:
            nome: Nome identificador do projeto
            valor: Valor (lucro/impacto) do projeto
            horas: Horas-especialista requeridas para o projeto
        """
        self.nome = nome
        self.valor = valor
        self.horas = horas
        self.razao = valor / horas if horas > 0 else 0  # Razão valor/horas
    
    def __repr__(self):
        return f"Projeto({self.nome}, V={self.valor}, E={self.horas}, V/E={self.razao:.2f})"


# ============================================================================
# FASE 1: ESTRATÉGIA GULOSA (GREEDY)
# ============================================================================

def resolver_guloso(projetos: List[Projeto], capacidade: int) -> Tuple[int, List[str], List[int]]:
    """
    Resolve o problema usando a estratégia Gulosa (Greedy).
    
    Abordagem: Ordena os projetos pela razão Valor/Horas (V/E) em ordem
    decrescente e seleciona projetos sequencialmente até esgotar a capacidade.
    
    IMPORTANTE: Esta estratégia NÃO garante a solução ótima. Ela é útil para
    demonstrar por que uma abordagem ingênua falha em problemas de otimização.
    
    Complexidade de Tempo: O(n log n) - dominado pela ordenação
    Complexidade de Espaço: O(1) - apenas variáveis de controle
    
    Args:
        projetos: Lista de objetos Projeto
        capacidade: Capacidade máxima de horas-especialista
    
    Returns:
        Tupla contendo:
        - valor_total: Valor total obtido
        - projetos_selecionados: Lista com nomes dos projetos escolhidos
        - indices_selecionados: Lista com índices dos projetos escolhidos
    """
    # Ordena projetos pela razão V/E em ordem decrescente
    projetos_ordenados = sorted(projetos, key=lambda p: p.razao, reverse=True)
    
    valor_total = 0
    horas_usadas = 0
    projetos_selecionados = []
    indices_selecionados = []
    
    # Seleciona projetos sequencialmente enquanto houver capacidade
    for i, projeto in enumerate(projetos_ordenados):
        if horas_usadas + projeto.horas <= capacidade:
            horas_usadas += projeto.horas
            valor_total += projeto.valor
            projetos_selecionados.append(projeto.nome)
            # Encontra o índice original do projeto
            indice_original = projetos.index(projeto)
            indices_selecionados.append(indice_original)
    
    return valor_total, projetos_selecionados, indices_selecionados


# ============================================================================
# FASE 2: SOLUÇÃO RECURSIVA PURA
# ============================================================================

def resolver_recursivo(projetos: List[Projeto], capacidade: int) -> int:
    """
    Resolve o problema usando recursão pura, explorando todas as combinações.
    
    Abordagem: Para cada projeto, temos duas opções:
    1. Incluir o projeto: valor do projeto + resolver(projetos restantes, capacidade - horas)
    2. Não incluir o projeto: resolver(projetos restantes, capacidade)
    
    Retorna o máximo entre essas duas opções.
    
    Fórmula de Recorrência:
    MaximoValor(i, c) = max(
        MaximoValor(i-1, c),                              # Não incluir projeto i
        Valor[i] + MaximoValor(i-1, c - Horas[i])        # Incluir projeto i
    )
    
    Caso Base: Se i == 0 ou c == 0, retorna 0
    
    IMPORTANTE: Esta solução sofre de redundância significativa, recalculando
    os mesmos subproblemas múltiplas vezes. É ineficiente para muitos projetos.
    
    Complexidade de Tempo: O(2^n) - explora todas as 2^n combinações possíveis
    Complexidade de Espaço: O(n) - profundidade da pilha de recursão
    
    Args:
        projetos: Lista de objetos Projeto
        capacidade: Capacidade máxima de horas-especialista
    
    Returns:
        Valor máximo obtido
    """
    
    def _recursivo_helper(indice: int, capacidade_restante: int) -> int:
        """
        Função auxiliar recursiva.
        
        Args:
            indice: Índice do projeto atual (começando de 0)
            capacidade_restante: Capacidade disponível restante
        
        Returns:
            Valor máximo para este subproblema
        """
        # CASO BASE: Se não há mais projetos ou capacidade é zero
        if indice == len(projetos) or capacidade_restante == 0:
            return 0
        
        projeto_atual = projetos[indice]
        
        # OPÇÃO 1: Não incluir o projeto atual
        valor_sem_incluir = _recursivo_helper(indice + 1, capacidade_restante)
        
        # OPÇÃO 2: Incluir o projeto atual (se couber)
        valor_com_incluir = 0
        if projeto_atual.horas <= capacidade_restante:
            valor_com_incluir = (
                projeto_atual.valor +
                _recursivo_helper(indice + 1, capacidade_restante - projeto_atual.horas)
            )
        
        # Retorna o máximo entre incluir e não incluir
        return max(valor_sem_incluir, valor_com_incluir)
    
    return _recursivo_helper(0, capacidade)


# ============================================================================
# FASE 3: PROGRAMAÇÃO DINÂMICA TOP-DOWN (MEMOIZAÇÃO)
# ============================================================================

def resolver_memoizacao(projetos: List[Projeto], capacidade: int) -> Tuple[int, List[str]]:
    """
    Resolve o problema usando Programação Dinâmica Top-Down com Memoização.
    
    Abordagem: Usa a mesma lógica recursiva da Fase 2, mas armazena os
    resultados de subproblemas já calculados em um dicionário (cache).
    Se um subproblema for solicitado novamente, o resultado é consultado
    no cache em vez de ser recalculado.
    
    Estrutura de Memoização:
    memo[(indice, capacidade)] = valor máximo para este subproblema
    
    Complexidade de Tempo: O(n * C) - cada subproblema é calculado apenas uma vez
    Complexidade de Espaço: O(n * C) - tamanho do cache de memoização
    
    Args:
        projetos: Lista de objetos Projeto
        capacidade: Capacidade máxima de horas-especialista
    
    Returns:
        Tupla contendo:
        - valor_total: Valor máximo obtido
        - projetos_selecionados: Lista com nomes dos projetos escolhidos
    """
    
    # Dicionário para armazenar resultados já calculados
    # Chave: (indice, capacidade_restante)
    # Valor: valor máximo para este subproblema
    memo: Dict[Tuple[int, int], int] = {}
    
    def _memoizado_helper(indice: int, capacidade_restante: int) -> int:
        """
        Função auxiliar recursiva com memoização.
        
        Args:
            indice: Índice do projeto atual
            capacidade_restante: Capacidade disponível restante
        
        Returns:
            Valor máximo para este subproblema
        """
        # CASO BASE
        if indice == len(projetos) or capacidade_restante == 0:
            return 0
        
        # Verifica se o resultado já foi calculado
        chave = (indice, capacidade_restante)
        if chave in memo:
            return memo[chave]
        
        projeto_atual = projetos[indice]
        
        # OPÇÃO 1: Não incluir o projeto atual
        valor_sem_incluir = _memoizado_helper(indice + 1, capacidade_restante)
        
        # OPÇÃO 2: Incluir o projeto atual (se couber)
        valor_com_incluir = 0
        if projeto_atual.horas <= capacidade_restante:
            valor_com_incluir = (
                projeto_atual.valor +
                _memoizado_helper(indice + 1, capacidade_restante - projeto_atual.horas)
            )
        
        # Armazena o resultado no cache
        resultado = max(valor_sem_incluir, valor_com_incluir)
        memo[chave] = resultado
        return resultado
    
    # Calcula o valor máximo
    valor_total = _memoizado_helper(0, capacidade)
    
    # Reconstrói a solução (quais projetos foram selecionados)
    projetos_selecionados = _reconstruir_solucao_memoizacao(
        projetos, capacidade, memo
    )
    
    return valor_total, projetos_selecionados


def _reconstruir_solucao_memoizacao(
    projetos: List[Projeto],
    capacidade: int,
    memo: Dict[Tuple[int, int], int]
) -> List[str]:
    """
    Reconstrói a solução a partir da tabela de memoização.
    
    Args:
        projetos: Lista de objetos Projeto
        capacidade: Capacidade máxima
        memo: Dicionário de memoização
    
    Returns:
        Lista com nomes dos projetos selecionados
    """
    projetos_selecionados = []
    indice = 0
    capacidade_restante = capacidade
    
    while indice < len(projetos) and capacidade_restante > 0:
        projeto = projetos[indice]
        
        # Verifica se o projeto foi incluído na solução ótima
        # Se incluir o projeto resulta no mesmo valor que não incluir,
        # significa que o projeto foi selecionado
        chave_com = (indice + 1, capacidade_restante - projeto.horas)
        chave_sem = (indice + 1, capacidade_restante)
        
        valor_com = memo.get(chave_com, 0) if projeto.horas <= capacidade_restante else -1
        valor_sem = memo.get(chave_sem, 0)
        
        if projeto.horas <= capacidade_restante and valor_com + projeto.valor == memo.get((indice, capacidade_restante), 0):
            projetos_selecionados.append(projeto.nome)
            capacidade_restante -= projeto.horas
        
        indice += 1
    
    return projetos_selecionados


# ============================================================================
# FASE 4: PROGRAMAÇÃO DINÂMICA BOTTOM-UP (ITERATIVA)
# ============================================================================

def resolver_bottom_up(projetos: List[Projeto], capacidade: int) -> Tuple[int, List[str], List[List[int]]]:
    """
    Resolve o problema usando Programação Dinâmica Bottom-Up (Iterativa).
    
    Abordagem: Constrói uma tabela T onde T[i][c] representa o valor máximo
    que pode ser obtido usando os primeiros i projetos com capacidade c.
    
    Estrutura da Tabela:
    - Linhas: Representam projetos (0 a n)
    - Colunas: Representam capacidades (0 a C)
    - T[i][c] = valor máximo com primeiros i projetos e capacidade c
    
    Recorrência:
    T[i][c] = max(
        T[i-1][c],                              # Não incluir projeto i
        Valor[i-1] + T[i-1][c - Horas[i-1]]   # Incluir projeto i
    )
    
    Caso Base: T[0][c] = 0 para todo c (sem projetos, valor é 0)
    
    Complexidade de Tempo: O(n * C) - preenchimento da tabela
    Complexidade de Espaço: O(n * C) - tamanho da tabela
    
    Args:
        projetos: Lista de objetos Projeto
        capacidade: Capacidade máxima de horas-especialista
    
    Returns:
        Tupla contendo:
        - valor_total: Valor máximo obtido
        - projetos_selecionados: Lista com nomes dos projetos escolhidos
        - tabela: A tabela de DP preenchida
    """
    n = len(projetos)
    
    # Cria a tabela de DP
    # T[i][c] = valor máximo com primeiros i projetos e capacidade c
    tabela = [[0 for _ in range(capacidade + 1)] for _ in range(n + 1)]
    
    # Preenche a tabela de forma iterativa
    for i in range(1, n + 1):
        projeto = projetos[i - 1]  # Índice do projeto (0-based)
        
        for c in range(capacidade + 1):
            # OPÇÃO 1: Não incluir o projeto i
            valor_sem_incluir = tabela[i - 1][c]
            
            # OPÇÃO 2: Incluir o projeto i (se couber)
            valor_com_incluir = 0
            if projeto.horas <= c:
                valor_com_incluir = projeto.valor + tabela[i - 1][c - projeto.horas]
            
            # Armazena o máximo na tabela
            tabela[i][c] = max(valor_sem_incluir, valor_com_incluir)
    
    # O valor máximo está na última célula da tabela
    valor_total = tabela[n][capacidade]
    
    # Reconstrói a solução (quais projetos foram selecionados)
    projetos_selecionados = _reconstruir_solucao_bottom_up(projetos, capacidade, tabela)
    
    return valor_total, projetos_selecionados, tabela


def _reconstruir_solucao_bottom_up(
    projetos: List[Projeto],
    capacidade: int,
    tabela: List[List[int]]
) -> List[str]:
    """
    Reconstrói a solução a partir da tabela de DP Bottom-Up.
    
    Percorre a tabela de trás para frente, verificando se cada projeto
    foi incluído na solução ótima.
    
    Args:
        projetos: Lista de objetos Projeto
        capacidade: Capacidade máxima
        tabela: Tabela de DP preenchida
    
    Returns:
        Lista com nomes dos projetos selecionados
    """
    projetos_selecionados = []
    i = len(projetos)
    c = capacidade
    
    # Percorre a tabela de trás para frente
    while i > 0 and c > 0:
        projeto = projetos[i - 1]
        
        # Verifica se o projeto foi incluído na solução ótima
        # Se tabela[i][c] != tabela[i-1][c], significa que o projeto foi incluído
        if tabela[i][c] != tabela[i - 1][c]:
            projetos_selecionados.append(projeto.nome)
            c -= projeto.horas
        
        i -= 1
    
    # Inverte a lista para manter a ordem original
    projetos_selecionados.reverse()
    return projetos_selecionados


# ============================================================================
# FUNÇÕES AUXILIARES PARA TESTES E VISUALIZAÇÃO
# ============================================================================

def exibir_tabela_dp(tabela: List[List[int]], projetos: List[Projeto], capacidade: int):
    """
    Exibe a tabela de DP de forma formatada.
    
    Args:
        tabela: Tabela de DP preenchida
        projetos: Lista de objetos Projeto
        capacidade: Capacidade máxima
    """
    print("\n" + "="*100)
    print("TABELA DE PROGRAMAÇÃO DINÂMICA BOTTOM-UP")
    print("="*100)
    
    # Cabeçalho com capacidades
    print("Projeto\\Cap", end="")
    for c in range(capacidade + 1):
        print(f"\t{c}", end="")
    print()
    
    # Linhas da tabela
    print("-" * 100)
    for i in range(len(projetos) + 1):
        if i == 0:
            print("(nenhum)", end="")
        else:
            print(f"{projetos[i-1].nome}", end="")
        
        for c in range(capacidade + 1):
            print(f"\t{tabela[i][c]}", end="")
        print()
    
    print("="*100 + "\n")


def executar_testes():
    """
    Executa os casos de teste conforme especificado no enunciado.
    """
    print("\n" + "="*100)
    print("TESTES DO PROBLEMA DA MOCHILA 0/1 (OTIMIZAÇÃO DE PORTFÓLIO)")
    print("="*100)
    
    # ========================================================================
    # CASO DE TESTE 1: Exemplo do Enunciado (Dados Padrão)
    # ========================================================================
    print("\n" + "-"*100)
    print("CASO DE TESTE 1: Exemplo do Enunciado")
    print("-"*100)
    
    projetos_teste1 = [
        Projeto("Projeto A", 12, 4),
        Projeto("Projeto B", 10, 3),
        Projeto("Projeto C", 7, 2),
        Projeto("Projeto D", 4, 3),
    ]
    capacidade_teste1 = 10
    
    print(f"\nCapacidade: {capacidade_teste1} horas-especialista")
    print("Projetos (Nome, Valor, Horas-Especialista, V/E):")
    for p in projetos_teste1:
        print(f"  {p}")
    
    # Fase 1: Gulosa
    valor_g, proj_g, _ = resolver_guloso(projetos_teste1, capacidade_teste1)
    print(f"\n[FASE 1 - ESTRATÉGIA GULOSA (GREEDY)]")
    print(f"  Valor Total: {valor_g}")
    print(f"  Projetos Selecionados: {proj_g}")
    print(f"  Horas Utilizadas: {sum(p.horas for p in projetos_teste1 if p.nome in proj_g)}")
    
    # Fase 2: Recursiva
    valor_r = resolver_recursivo(projetos_teste1, capacidade_teste1)
    print(f"\n[FASE 2 - SOLUÇÃO RECURSIVA PURA]")
    print(f"  Valor Total: {valor_r}")
    
    # Fase 3: Memoização
    valor_m, proj_m = resolver_memoizacao(projetos_teste1, capacidade_teste1)
    print(f"\n[FASE 3 - PROGRAMAÇÃO DINÂMICA TOP-DOWN (MEMOIZAÇÃO)]")
    print(f"  Valor Total: {valor_m}")
    print(f"  Projetos Selecionados: {proj_m}")
    print(f"  Horas Utilizadas: {sum(p.horas for p in projetos_teste1 if p.nome in proj_m)}")
    
    # Fase 4: Bottom-Up
    valor_b, proj_b, tabela_b = resolver_bottom_up(projetos_teste1, capacidade_teste1)
    print(f"\n[FASE 4 - PROGRAMAÇÃO DINÂMICA BOTTOM-UP (ITERATIVA)]")
    print(f"  Valor Total: {valor_b}")
    print(f"  Projetos Selecionados: {proj_b}")
    print(f"  Horas Utilizadas: {sum(p.horas for p in projetos_teste1 if p.nome in proj_b)}")
    
    exibir_tabela_dp(tabela_b, projetos_teste1, capacidade_teste1)
    
    print(f"\n✓ ANÁLISE COMPARATIVA:")
    print(f"  - Gulosa: {valor_g} (Ótima: {valor_b}) - {'✓ ÓTIMA' if valor_g == valor_b else '✗ SUB-ÓTIMA'}")
    print(f"  - Recursiva: {valor_r} (Ótima: {valor_b}) - {'✓ ÓTIMA' if valor_r == valor_b else '✗ FALHA'}")
    print(f"  - Memoização: {valor_m} (Ótima: {valor_b}) - {'✓ ÓTIMA' if valor_m == valor_b else '✗ FALHA'}")
    print(f"  - Bottom-Up: {valor_b} - ✓ ÓTIMA")
    
    # ========================================================================
    # CASO DE TESTE 2: Demonstração de Falha da Estratégia Gulosa
    # ========================================================================
    print("\n" + "-"*100)
    print("CASO DE TESTE 2: Demonstração de Falha da Estratégia Gulosa")
    print("-"*100)
    
    projetos_teste2 = [
        Projeto("Projeto X", 60, 10),  # V/E = 6.0
        Projeto("Projeto Y", 50, 9),   # V/E = 5.56
        Projeto("Projeto Z", 40, 8),   # V/E = 5.0
    ]
    capacidade_teste2 = 10
    
    print(f"\nCapacidade: {capacidade_teste2} horas-especialista")
    print("Projetos (Nome, Valor, Horas-Especialista, V/E):")
    for p in projetos_teste2:
        print(f"  {p}")
    
    # Fase 1: Gulosa
    valor_g, proj_g, _ = resolver_guloso(projetos_teste2, capacidade_teste2)
    print(f"\n[FASE 1 - ESTRATÉGIA GULOSA (GREEDY)]")
    print(f"  Valor Total: {valor_g}")
    print(f"  Projetos Selecionados: {proj_g}")
    
    # Fase 4: Bottom-Up (Ótima)
    valor_b, proj_b, _ = resolver_bottom_up(projetos_teste2, capacidade_teste2)
    print(f"\n[FASE 4 - PROGRAMAÇÃO DINÂMICA BOTTOM-UP (ÓTIMA)]")
    print(f"  Valor Total: {valor_b}")
    print(f"  Projetos Selecionados: {proj_b}")
    
    print(f"\n✓ ANÁLISE:")
    if valor_g == valor_b:
        print(f"  - Gulosa: {valor_g} (Ótima: {valor_b}) - ✓ ÓTIMA")
    else:
        print(f"  - Gulosa: {valor_g} (Ótima: {valor_b}) - ✗ SUB-ÓTIMA (FALHA DEMONSTRADA)")
    
    # ========================================================================
    # CASO DE TESTE 3: Capacidade Pequena
    # ========================================================================
    print("\n" + "-"*100)
    print("CASO DE TESTE 3: Capacidade Pequena")
    print("-"*100)
    
    projetos_teste3 = [
        Projeto("Projeto P1", 15, 5),
        Projeto("Projeto P2", 12, 4),
        Projeto("Projeto P3", 8, 3),
        Projeto("Projeto P4", 5, 2),
    ]
    capacidade_teste3 = 5
    
    print(f"\nCapacidade: {capacidade_teste3} horas-especialista")
    print("Projetos (Nome, Valor, Horas-Especialista, V/E):")
    for p in projetos_teste3:
        print(f"  {p}")
    
    # Fase 1: Gulosa
    valor_g, proj_g, _ = resolver_guloso(projetos_teste3, capacidade_teste3)
    print(f"\n[FASE 1 - ESTRATÉGIA GULOSA]")
    print(f"  Valor Total: {valor_g}")
    print(f"  Projetos Selecionados: {proj_g}")
    
    # Fase 4: Bottom-Up
    valor_b, proj_b, _ = resolver_bottom_up(projetos_teste3, capacidade_teste3)
    print(f"\n[FASE 4 - PROGRAMAÇÃO DINÂMICA BOTTOM-UP]")
    print(f"  Valor Total: {valor_b}")
    print(f"  Projetos Selecionados: {proj_b}")
    
    print(f"\n✓ ANÁLISE:")
    print(f"  - Gulosa: {valor_g} (Ótima: {valor_b}) - {'✓ ÓTIMA' if valor_g == valor_b else '✗ SUB-ÓTIMA'}")
    
    # ========================================================================
    # CASO DE TESTE 4: Capacidade Grande
    # ========================================================================
    print("\n" + "-"*100)
    print("CASO DE TESTE 4: Capacidade Grande (Todos os Projetos Cabem)")
    print("-"*100)
    
    projetos_teste4 = [
        Projeto("Projeto Q1", 20, 3),
        Projeto("Projeto Q2", 15, 2),
        Projeto("Projeto Q3", 10, 2),
    ]
    capacidade_teste4 = 20
    
    print(f"\nCapacidade: {capacidade_teste4} horas-especialista")
    print("Projetos (Nome, Valor, Horas-Especialista, V/E):")
    for p in projetos_teste4:
        print(f"  {p}")
    
    # Fase 1: Gulosa
    valor_g, proj_g, _ = resolver_guloso(projetos_teste4, capacidade_teste4)
    print(f"\n[FASE 1 - ESTRATÉGIA GULOSA]")
    print(f"  Valor Total: {valor_g}")
    print(f"  Projetos Selecionados: {proj_g}")
    
    # Fase 4: Bottom-Up
    valor_b, proj_b, _ = resolver_bottom_up(projetos_teste4, capacidade_teste4)
    print(f"\n[FASE 4 - PROGRAMAÇÃO DINÂMICA BOTTOM-UP]")
    print(f"  Valor Total: {valor_b}")
    print(f"  Projetos Selecionados: {proj_b}")
    
    print(f"\n✓ ANÁLISE:")
    print(f"  - Gulosa: {valor_g} (Ótima: {valor_b}) - {'✓ ÓTIMA' if valor_g == valor_b else '✗ SUB-ÓTIMA'}")
    
    # ========================================================================
    # RESUMO FINAL COM ANÁLISE DE COMPLEXIDADE
    # ========================================================================
    print("\n" + "="*100)
    print("RESUMO DA ANÁLISE DE COMPLEXIDADE")
    print("="*100)
    print("""
FASE 1 - ESTRATÉGIA GULOSA (GREEDY):
  Complexidade de Tempo: O(n log n) - dominado pela ordenação
  Complexidade de Espaço: O(1) - apenas variáveis de controle
  Observação: Não garante solução ótima; pode falhar em cenários específicos

FASE 2 - SOLUÇÃO RECURSIVA PURA:
  Complexidade de Tempo: O(2^n) - explora todas as 2^n combinações
  Complexidade de Espaço: O(n) - profundidade da pilha de recursão
  Observação: Ineficiente; sofre de redundância significativa

FASE 3 - PROGRAMAÇÃO DINÂMICA TOP-DOWN (MEMOIZAÇÃO):
  Complexidade de Tempo: O(n * C) - cada subproblema calculado uma vez
  Complexidade de Espaço: O(n * C) - tamanho do cache
  Observação: Muito mais eficiente que recursão pura

FASE 4 - PROGRAMAÇÃO DINÂMICA BOTTOM-UP (ITERATIVA):
  Complexidade de Tempo: O(n * C) - preenchimento da tabela
  Complexidade de Espaço: O(n * C) - tamanho da tabela
  Observação: Melhor solução prática; sem overhead de recursão

CONCLUSÃO:
As fases 3 e 4 são as mais eficientes e garantem a solução ótima.
A Fase 4 é preferida em aplicações práticas por evitar overhead de recursão.
""")
    print("="*100 + "\n")


if __name__ == "__main__":
    executar_testes()
