# Sistema de Gestão de Academia

Projeto Avaliativo AV2 – sistema em Python (terminal) para gerenciar alunos, planos, matrículas e mensalidades de uma academia.

## Integrantes
- Delosmar Lacerda dos Santos Filho
- Jobson Francisco

## Problema de negócio
Muitas academias pequenas controlam alunos e mensalidades em papel ou planilhas, o que gera
erros, matrículas duplicadas, cobranças esquecidas e falta de visão da receita. Este sistema
centraliza o cadastro, gera as mensalidades de cada matrícula e aplica as regras de negócio
automaticamente.

## Funcionalidades
- **Alunos:** cadastrar, listar, atualizar e remover (CPF validado e sem duplicidade).
- **Planos:** cadastrar, listar, atualizar e remover (ex.: Mensal, Trimestral, Anual).
- **Matrículas:** matricular aluno em um plano (data de término calculada), listar e cancelar.
- **Mensalidades:** gerar as parcelas de uma matrícula (uma por mês do plano), listar (todas,
  por aluno ou em aberto), registrar pagamento e emitir relatório de pagas, pendentes e atrasadas.
- **Relatório:** total de alunos, planos, matrículas ativas/canceladas e receita mensal.
- **Regras de negócio:**
  - aluno só pode ter 1 matrícula ativa;
  - não é possível remover aluno ou plano com matrícula ativa;
  - só matrícula ativa gera mensalidades, e uma matrícula não gera mensalidades duas vezes;
  - uma mensalidade já paga não pode ser paga novamente.
- **Persistência:** dados salvos em arquivos JSON na pasta `data/`.

## Menu principal
```
===== SISTEMA DE ACADEMIA =====
1. Alunos
2. Planos
3. Matrículas
4. Relatório
5. Mensalidades
0. Sair
```

## Como executar
Requisito: Python 3.10 ou superior (sem bibliotecas externas).

```bash
python main.py
```

### Fluxo de uso sugerido
1. Cadastre um aluno (menu 1) e um plano (menu 2).
2. Matricule o aluno no plano (menu 3).
3. Em Mensalidades (menu 5), gere as parcelas informando o ID da matrícula.
4. Registre os pagamentos e consulte o relatório de mensalidades.

## Como rodar os testes
```bash
python -m unittest discover -s tests -t . -v
```

## Estrutura de pastas
```
sistema_academia/
├── main.py                    # menu interativo
├── mensalidades.py            # módulo de mensalidades (gerar, listar, pagar, relatório)
├── models/                    # classes Aluno, Plano, Matricula
├── services/
│   ├── academia_service.py    # regras de negócio (CRUD e relatório)
│   └── storage.py             # persistência em JSON
├── utils/validacoes.py        # validações (CPF, telefone, valores, datas)
├── tests/                     # testes automatizados (unittest)
├── data/                      # arquivos JSON gerados em execução
├── docs/img/                  # capturas de tela da demonstração
├── README.md
└── requirements.txt
```

## Conceitos aplicados
POO (dataclasses), modularização, tratamento de exceções (`ErroNegocio`), validação de entrada,
persistência de dados, testes automatizados e controle de versão com Git (branches e pull requests).

## Demonstração

Sistema em execução com dados de exemplo (`python main.py`):

![Cadastros](docs/img/demo_cadastros.png)

![Matrículas e relatório](docs/img/demo_matriculas_relatorio.png)

![Validações e regras de negócio](docs/img/demo_validacoes.png)

Testes automatizados:

![Testes](docs/img/demo_testes.png)

## Fluxo de trabalho (Git)

- Branch principal: `main` (versão estável).
- Novas funcionalidades e documentação são feitas em branches `feature/...` e `docs/...` e integradas por Pull Request.
- Mensagens de commit seguem o padrão `feat`, `fix`, `test`, `docs` e `chore`.
