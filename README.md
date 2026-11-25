# Sistema de Gestão de Academia

Projeto Avaliativo AV2 – sistema em Python (terminal) para gerenciar alunos, planos e matrículas de uma academia.

## Integrantes
- Delosmar Lacerda dos Santos Filho — Matrícula: 03364457
- Jobson Francisco

## Problema de negócio
Muitas academias pequenas controlam alunos e mensalidades em papel ou planilhas, o que gera
erros, matrículas duplicadas e falta de visão da receita. Este sistema centraliza o cadastro e
aplica regras de negócio automaticamente.

## Funcionalidades
- **Alunos:** cadastrar, listar, atualizar e remover (CPF validado e sem duplicidade).
- **Planos:** cadastrar, listar, atualizar e remover (ex.: Mensal, Trimestral, Anual).
- **Matrículas:** matricular aluno em um plano (data de término calculada), listar e cancelar.
- **Relatório:** total de alunos, matrículas ativas/canceladas e receita mensal.
- **Regras:** aluno só pode ter 1 matrícula ativa; não remove aluno/plano com matrícula ativa.
- **Armazenamento:** dados mantidos exclusivamente em memória utilizando listas Python durante a execução.

## Como executar
Requisito: Python 3.10 ou superior (sem bibliotecas externas).

```bash
python main.py