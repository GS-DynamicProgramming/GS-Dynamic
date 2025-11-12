# Otimização no Futuro do Trabalho — Problema do Portfólio

## 📋 Informações do Projeto

**Nome do Projeto:** Otimização no Futuro do Trabalho — Problema do Portfólio

**Disciplina:** Dynamic Programming

**Curso:** Engenharia de Software

**Semestre:** 2o SEM/2025

**Professor:** Marcelo Amorim

**Instituição:** FIAP - Global Solution

**Turmas:** 2ESR | 2ESPG | 2ESA

---

## 👥 Integrantes do Projeto

| Nome | RM |
|------|-----|
| Arthur Galvão Alves | RM554462 |
| Felipe Braunstein e Silva | RM554483 |
| Lorenzo Hayashi Mangini | RM554901 |

---

## 🎯 Descrição do Problema

### Contexto

No cenário do Futuro do Trabalho, uma empresa de consultoria ou desenvolvimento de tecnologia enfrenta um desafio crítico: otimizar a alocação de seu recurso mais valioso — o tempo e a expertise de seus colaboradores mais qualificados. A empresa possui uma capacidade limitada de **Horas-Especialista** para o próximo trimestre e precisa decidir quais projetos aceitar para maximizar o valor total (lucro ou impacto estratégico).

### Definição Formal

Dado um conjunto de **n** projetos, onde cada projeto **i** possui:

- **V[i]:** Valor (lucro ou impacto estratégico) do projeto
- **E[i]:** Horas-Especialista requeridas para completar o projeto

E uma capacidade máxima **C** de Horas-Especialista disponíveis, o objetivo é **selecionar um subconjunto de projetos que maximize o valor total sem exceder a capacidade disponível**.

Este é um problema clássico de otimização combinatória, conhecido como **Problema da Mochila 0/1 (0/1 Knapsack Problem)**, onde cada projeto pode ser selecionado (1) ou não (0).

### Dados de Exemplo (do Enunciado)

| Projeto | Valor (V) | Horas-Especialista (E) | Razão V/E |
|---------|-----------|------------------------|-----------|
| Projeto A | 12 | 4 | 3.00 |
| Projeto B | 10 | 3 | 3.33 |
| Projeto C | 7 | 2 | 3.50 |
| Projeto D | 4 | 3 | 1.33 |

**Capacidade Máxima:** C = 10 horas-especialista

---

## 🧩 Implementação: Quatro Fases Obrigatórias

### Fase 1: Estratégia Gulosa (Greedy)

**Conceito:** A abordagem gulosa seleciona projetos de forma sequencial, priorizando aqueles com a maior relação Valor/Horas-Especialista (V/E).

**Complexidade:** O(n log n) de tempo, O(1) de espaço

**Observação:** Não garante a solução ótima.

---

### Fase 2: Solução Recursiva Pura

**Conceito:** Explora todas as combinações possíveis de projetos, retornando o valor máximo alcançável.

**Complexidade:** O(2^n) de tempo, O(n) de espaço

**Observação:** Sofre de redundância significativa, recalculando subproblemas.

---

### Fase 3: Programação Dinâmica Top-Down (Memoização)

**Conceito:** Otimiza a solução recursiva armazenando resultados já calculados em um dicionário (cache).

**Complexidade:** O(n × C) de tempo, O(n × C) de espaço

**Observação:** Muito mais eficiente que recursão pura.

---

### Fase 4: Programação Dinâmica Bottom-Up (Iterativa)

**Conceito:** Constrói uma tabela T onde T[i][c] representa o valor máximo com os primeiros i projetos e capacidade c.

**Complexidade:** O(n × C) de tempo, O(n × C) de espaço

**Observação:** Melhor solução prática, sem overhead de recursão.

---

## 💻 Como Executar no VS Code

### 1. Abrir o VS Code

```bash
code .
```

### 2. Abrir o Terminal Integrado

Pressione `Ctrl + ~` (ou `Cmd + ~` no Mac) para abrir o terminal integrado do VS Code.

### 3. Executar o Código

```bash
python3 portfolio_optimization.py
```

Ou simplesmente:

```bash
python portfolio_optimization.py
```

### 4. Visualizar os Resultados

O programa executará automaticamente os 4 casos de teste e exibirá:

- Resultados de cada fase (Gulosa, Recursiva, Memoização, Bottom-Up)
- Tabela de Programação Dinâmica
- Análise comparativa de desempenho
- Resumo das complexidades de tempo e espaço

---

## 📊 Análise Comparativa de Desempenho

| Fase | Abordagem | Complexidade de Tempo | Complexidade de Espaço | Garantia de Ótimo |
|------|-----------|----------------------|----------------------|-------------------|
| 1 | Greedy | O(n log n) | O(1) | ✗ Não |
| 2 | Recursiva | O(2^n) | O(n) | ✓ Sim |
| 3 | Memoização | O(n × C) | O(n × C) | ✓ Sim |
| 4 | Bottom-Up | O(n × C) | O(n × C) | ✓ Sim |

---

## 🧪 Casos de Teste

### Caso 1: Exemplo do Enunciado
- Capacidade: 10 horas
- Projetos: A (V=12, E=4), B (V=10, E=3), C (V=7, E=2), D (V=4, E=3)
- Solução Ótima: A + B + C = 29

### Caso 2: Demonstração de Falha da Estratégia Gulosa
- Capacidade: 10 horas
- Projetos: X (V=60, E=10), Y (V=50, E=9), Z (V=40, E=8)

### Caso 3: Capacidade Pequena
- Capacidade: 5 horas
- Projetos: P1 (V=15, E=5), P2 (V=12, E=4), P3 (V=8, E=3), P4 (V=5, E=2)

### Caso 4: Capacidade Grande
- Capacidade: 20 horas
- Projetos: Q1 (V=20, E=3), Q2 (V=15, E=2), Q3 (V=10, E=2)

---

## 📝 Estrutura do Projeto

```
portfolio_optimization_vscode/
├── portfolio_optimization.py   # Código Python com as 4 fases
├── README.md                   # Este arquivo
└── .gitignore                  # (Opcional) Para ignorar arquivos desnecessários
```

---

## ✅ Requisitos

- **Python:** 3.7 ou superior
- **Dependências:** Nenhuma (apenas biblioteca padrão)

---

## 🚀 Dicas para VS Code

1. **Sintaxe Highlighting:** O VS Code reconhece automaticamente arquivos `.py`
2. **Debugging:** Pressione `F5` para iniciar o debugger
3. **Linting:** Instale a extensão Python para melhor experiência
4. **Formatação:** Use `Shift + Alt + F` para formatar o código

---

## 📚 Análise de Complexidade

**FASE 1 - ESTRATÉGIA GULOSA (GREEDY):**
- Complexidade de Tempo: O(n log n)
- Complexidade de Espaço: O(1)
- Observação: Não garante solução ótima

**FASE 2 - SOLUÇÃO RECURSIVA PURA:**
- Complexidade de Tempo: O(2^n)
- Complexidade de Espaço: O(n)
- Observação: Ineficiente; sofre de redundância significativa

**FASE 3 - PROGRAMAÇÃO DINÂMICA TOP-DOWN (MEMOIZAÇÃO):**
- Complexidade de Tempo: O(n * C)
- Complexidade de Espaço: O(n * C)
- Observação: Muito mais eficiente que recursão pura

**FASE 4 - PROGRAMAÇÃO DINÂMICA BOTTOM-UP (ITERATIVA):**
- Complexidade de Tempo: O(n * C)
- Complexidade de Espaço: O(n * C)
- Observação: Melhor solução prática; sem overhead de recursão

---