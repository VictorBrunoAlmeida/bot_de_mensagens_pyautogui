import webbrowser
import pyautogui
from time import sleep
import argparse
import re
import csv
import os
import random
from datetime import datetime

telefones =[5524993012028, 5529837428973234, 5524993012028]

# Mensagem padrão
DEFAULT_MESSAGE = (
    "Oi, tudo bem? Sou o Bruno, estou entrando em contato para te oferecer meu serviço de desenvolvimento de sites."
)

# Validação simples E.164 (apenas dígitos, 10 a 15)
PADRAO_E164 = re.compile(r"^\d{10,15}$")

def numero_valido(telefone):
    telefone_str = str(telefone).strip()
    return bool(PADRAO_E164.match(telefone_str))

def deduplicar_preservando_ordem(items):
    vistos = set()
    unicos = []
    for item in items:
        if item not in vistos:
            vistos.add(item)
            unicos.append(item)
    return unicos

def ler_telefones_arquivo(caminho):
    if not caminho:
        return []
    if not os.path.exists(caminho):
        print(f"Arquivo não encontrado: {caminho}")
        return []
    numeros = []
    with open(caminho, "r", encoding="utf-8") as f:
        for linha in f:
            linha = linha.strip()
            if not linha or linha.startswith("#"):
                continue
            partes = [p.strip() for p in linha.split(",")]
            numeros.extend([p for p in partes if p])
    return numeros

def registrar_csv(caminho_csv, telefone, status, erro=""):
    existe = os.path.exists(caminho_csv)
    with open(caminho_csv, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not existe:
            writer.writerow(["timestamp", "telefone", "status", "erro"])
        writer.writerow([datetime.now().isoformat(timespec="seconds"), str(telefone), status, erro])


def enviar_mensagem(telefone, mensagem):
    try:
        webbrowser.open(f"https://api.whatsapp.com/send?phone={telefone}")
        sleep(10)
        pyautogui.click(1017,310)
        sleep(2)
        pyautogui.click(736,990)
        sleep(2)
        pyautogui.typewrite(mensagem)
        pyautogui.press("enter")
        return True, ""
    except Exception as exc:
        return False, str(exc)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Envio automático de mensagem no WhatsApp Web")
    parser.add_argument("--phones", "-p", default="", help="Números separados por vírgula (somente dígitos)")
    parser.add_argument("--phones-file", "-f", default="", help="Arquivo com números (um por linha ou separados por vírgula)")
    parser.add_argument("--message", "-m", default=DEFAULT_MESSAGE, help="Mensagem a enviar")
    parser.add_argument("--delay", type=float, default=1.0, help="Atraso base entre envios (s)")
    parser.add_argument("--jitter", type=float, default=0.5, help="Variação aleatória adicional 0..jitter (s)")
    parser.add_argument("--dry-run", action="store_true", help="Somente valida e relata, não envia")
    parser.add_argument("--unique", action="store_true", help="Remove números duplicados, preservando ordem")
    parser.add_argument("--csv", default="resultados.csv", help="Arquivo CSV para registrar resultados")
    args = parser.parse_args()

    pyautogui.FAILSAFE = True
    pyautogui.PAUSE = 0.3

    lista_cli = [p.strip() for p in args.phones.split(",") if p.strip()] if args.phones else []
    lista_arquivo = ler_telefones_arquivo(args.phones_file)
    lista_padrao = [str(t) for t in telefones]

    todos = lista_cli or lista_arquivo or lista_padrao
    if args.unique:
        todos = deduplicar_preservando_ordem(todos)

    invalidos = []
    enviados = 0
    pulados = 0

    for telefone in todos:
        tel = str(telefone).strip()
        if not numero_valido(tel):
            invalidos.append(tel)
            registrar_csv(args.csv, tel, "skipped_invalid")
            pulados += 1
            continue

        if args.dry_run:
            registrar_csv(args.csv, tel, "dry_run")
            pulados += 1
            continue

        ok, erro = enviar_mensagem(tel, args.message)
        if ok:
            registrar_csv(args.csv, tel, "sent")
            enviados += 1
        else:
            registrar_csv(args.csv, tel, "error", erro)

        atraso = args.delay + random.uniform(0, max(0.0, args.jitter))
        sleep(max(0.0, atraso))

    if invalidos:
        pyautogui.alert("Números inválidos:\n" + "\n".join(invalidos))

    print(f"Enviados: {enviados} | Pulados: {pulados} | Inválidos: {len(invalidos)}")
    



    