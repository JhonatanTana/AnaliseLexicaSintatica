"""
Calculadora de expressões aritméticas feita com PLY.

Lê uma expressão por linha e imprime o resultado, ou a mensagem de
erro léxico ou sintático.

Uso:
    python calculadora.py                modo interativo
    python calculadora.py exemplos.txt   lê as expressões de um arquivo

No modo interativo, saia com Ctrl+D (Linux/macOS) ou Ctrl+Z e Enter (Windows).
"""
import sys

from lexico import ErroLexico, lexer
from sintatico import ErroSintatico, parser

PROMPT = 'calc> '


def calcular(expressao):
    """Faz a análise léxica e sintática e devolve o valor da expressão."""
    return parser.parse(expressao, lexer=lexer)


def apontar(linha, posicao):
    """Repete a linha e põe um ^ embaixo da posição do erro."""
    return f'  {linha}\n  {" " * posicao}^'


def avaliar(linha):
    """Devolve o texto a imprimir para uma linha: o resultado ou o erro."""
    try:
        return str(calcular(linha))
    except ErroLexico as erro:
        return f'Erro léxico: {erro}\n{apontar(linha, erro.posicao)}'
    except ErroSintatico as erro:
        posicao = len(linha) if erro.posicao is None else erro.posicao
        return f'Erro sintático: {erro}\n{apontar(linha, posicao)}'
    except ZeroDivisionError:
        return 'Erro: divisão por zero'


def ler_linhas(arquivo=None):
    """Entrega as linhas uma por vez: do arquivo ou do teclado."""
    if arquivo:
        with open(arquivo, encoding='utf-8-sig') as entrada:
            for linha in entrada.read().splitlines():
                print(PROMPT + linha)  # mostra a linha, como se fosse digitada
                yield linha
    else:
        while True:
            try:
                yield input(PROMPT)
            except EOFError:
                print()
                return


def main():
    arquivo = sys.argv[1] if len(sys.argv) > 1 else None
    try:
        for linha in ler_linhas(arquivo):
            if linha.strip():  # ignora linhas em branco
                print(avaliar(linha))
    except KeyboardInterrupt:  # Ctrl+C
        print()


if __name__ == '__main__':
    main()
