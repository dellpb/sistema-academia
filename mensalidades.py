"""Módulo de Mensalidades - gera, lista e baixa as cobranças das matrículas.

Os dados são salvos em data/mensalidades.json (mesma pasta dos outros JSON).
"""
import calendar
import json
from datetime import date
from pathlib import Path

from utils.validacoes import ErroNegocio

ARQUIVO = Path(__file__).resolve().parent / "data" / "mensalidades.json"


# ---------- Persistência ----------
def carregar() -> list[dict]:
    if not ARQUIVO.exists():
        return []
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        raise ErroNegocio("Não foi possível ler data/mensalidades.json.")


def salvar(mensalidades: list[dict]) -> None:
    ARQUIVO.parent.mkdir(parents=True, exist_ok=True)
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(mensalidades, f, ensure_ascii=False, indent=2)


# ---------- Auxiliares ----------
def ler_inteiro(mensagem: str) -> int:
    try:
        return int(input(mensagem).strip())
    except ValueError:
        raise ErroNegocio("Digite um número inteiro válido.")


def formatar_data(iso: str) -> str:
    return date.fromisoformat(iso).strftime("%d/%m/%Y")


def adicionar_meses(data: date, meses: int) -> date:
    mes_total = data.month - 1 + meses
    ano = data.year + mes_total // 12
    mes = mes_total % 12 + 1
    dia = min(data.day, calendar.monthrange(ano, mes)[1])
    return date(ano, mes, dia)


def situacao(m: dict) -> str:
    if m["status"] == "paga":
        return "PAGA"
    if date.fromisoformat(m["vencimento"]) < date.today():
        return "ATRASADA"
    return "PENDENTE"


def nome_aluno(svc, aluno_id: int) -> str:
    try:
        return svc.buscar_aluno(aluno_id).nome
    except ErroNegocio:
        return "(removido)"


def matricula_ativa(m) -> bool:
    return str(m.status).lower().startswith("ativ")


def proximo_id(mensalidades: list[dict]) -> int:
    return max((m["id"] for m in mensalidades), default=0) + 1


# ---------- Operações ----------
def gerar_mensalidades(svc) -> None:
    matricula_id = ler_inteiro("ID da matrícula: ")
    matricula = next((m for m in svc.listar_matriculas() if m.id == matricula_id), None)
    if matricula is None:
        raise ErroNegocio("Matrícula não encontrada.")
    if not matricula_ativa(matricula):
        raise ErroNegocio("Só é possível gerar mensalidades de matrícula ativa.")

    mensalidades = carregar()
    if any(m["matricula_id"] == matricula_id for m in mensalidades):
        raise ErroNegocio("Essa matrícula já tem mensalidades geradas.")

    plano = svc.buscar_plano(matricula.plano_id)
    inicio = date.fromisoformat(matricula.data_inicio)
    novo_id = proximo_id(mensalidades)

    for numero in range(plano.duracao_meses):
        mensalidades.append({
            "id": novo_id + numero,
            "matricula_id": matricula_id,
            "aluno_id": matricula.aluno_id,
            "numero": numero + 1,
            "valor": float(plano.valor_mensal),
            "vencimento": adicionar_meses(inicio, numero).isoformat(),
            "status": "pendente",
            "data_pagamento": None,
        })
    salvar(mensalidades)
    print(f"{plano.duracao_meses} mensalidades geradas de R$ {plano.valor_mensal:.2f}.")


def imprimir(svc, lista: list[dict]) -> None:
    if not lista:
        print("Nenhuma mensalidade encontrada.")
        return
    for m in lista:
        print(f"[{m['id']}] {nome_aluno(svc, m['aluno_id'])} | Matrícula {m['matricula_id']} | "
              f"Parcela {m['numero']} | R$ {m['valor']:.2f} | "
              f"Vence {formatar_data(m['vencimento'])} | {situacao(m)}")


def listar_mensalidades(svc) -> None:
    imprimir(svc, carregar())


def listar_por_aluno(svc) -> None:
    aluno_id = ler_inteiro("ID do aluno: ")
    imprimir(svc, [m for m in carregar() if m["aluno_id"] == aluno_id])


def listar_em_aberto(svc) -> None:
    imprimir(svc, [m for m in carregar() if m["status"] != "paga"])


def pagar_mensalidade(svc) -> None:
    mensalidade_id = ler_inteiro("ID da mensalidade: ")
    mensalidades = carregar()
    m = next((x for x in mensalidades if x["id"] == mensalidade_id), None)
    if m is None:
        raise ErroNegocio("Mensalidade não encontrada.")
    if m["status"] == "paga":
        raise ErroNegocio("Essa mensalidade já foi paga.")
    m["status"] = "paga"
    m["data_pagamento"] = date.today().isoformat()
    salvar(mensalidades)
    print(f"Pagamento de R$ {m['valor']:.2f} registrado.")


def relatorio_mensalidades(svc) -> None:
    mensalidades = carregar()
    pagas = [m for m in mensalidades if m["status"] == "paga"]
    atrasadas = [m for m in mensalidades if situacao(m) == "ATRASADA"]
    pendentes = [m for m in mensalidades if situacao(m) == "PENDENTE"]
    print("\n--- RELATÓRIO DE MENSALIDADES ---")
    print(f"Pagas:     {len(pagas):3d} | R$ {sum(m['valor'] for m in pagas):.2f} recebidos")
    print(f"Pendentes: {len(pendentes):3d} | R$ {sum(m['valor'] for m in pendentes):.2f} a vencer")
    print(f"Atrasadas: {len(atrasadas):3d} | R$ {sum(m['valor'] for m in atrasadas):.2f} em atraso")


# ---------- Menu ----------
def menu_mensalidades(svc) -> None:
    while True:
        print("\n--- MENSALIDADES ---")
        print("1. Gerar mensalidades de uma matrícula\n2. Listar todas\n3. Listar por aluno")
        print("4. Listar em aberto\n5. Registrar pagamento\n6. Relatório\n0. Voltar")
        opcao = input("Opção: ").strip()
        try:
            if opcao == "1":
                gerar_mensalidades(svc)
            elif opcao == "2":
                listar_mensalidades(svc)
            elif opcao == "3":
                listar_por_aluno(svc)
            elif opcao == "4":
                listar_em_aberto(svc)
            elif opcao == "5":
                pagar_mensalidade(svc)
            elif opcao == "6":
                relatorio_mensalidades(svc)
            elif opcao == "0":
                return
            else:
                print("Opção inválida.")
        except ErroNegocio as erro:
            print(f"Erro: {erro}")