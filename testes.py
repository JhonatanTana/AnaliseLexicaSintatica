"""
Testes da calculadora: os exemplos do enunciado e alguns casos extras.

Uso: python testes.py
"""
import sys

from calculadora import calcular
from lexico import ErroLexico
from sintatico import ErroSintatico

ERRO_LEXICO = 'erro léxico'
ERRO_SINTATICO = 'erro sintático'
DIVISAO_POR_ZERO = 'divisão por zero'

# (entrada, resultado esperado): a tabela do enunciado
EXEMPLOS_DO_ENUNCIADO = [
    ('2 + 3 * 4', 14),
    ('(2 + 3) * 4', 20),
    ('10 - 4 - 3', 3),
    ('7 / 2', 3.5),
    ('1.5 + 2.5 * 2', 6.5),
    ('2 + * 3', ERRO_SINTATICO),
    ('2 $ 3', ERRO_LEXICO),
]

# Mais casos de precedência, associatividade e erro
CASOS_EXTRAS = [
    ('2 * 3 + 4', 10),           # * antes de +
    ('8 / 4 / 2', 1.0),          # (8 / 4) / 2, associatividade à esquerda
    ('2 - 3 + 4', 3),            # (2 - 3) + 4
    ('((7))', 7),
    ('0.5 * (10 - 4) / 3', 1.0),
    ('(2 + 3', ERRO_SINTATICO),  # parêntese não foi fechado
    ('2 3', ERRO_SINTATICO),     # falta operador
    ('2 +', ERRO_SINTATICO),     # linha acaba antes da hora
    ('3,5 + 1', ERRO_LEXICO),    # decimal usa ponto, não vírgula
    ('1 / 0', DIVISAO_POR_ZERO),
]


def resultado(expressao):
    """Valor da expressão, ou o tipo de erro, como texto."""
    try:
        return calcular(expressao)
    except ErroLexico:
        return ERRO_LEXICO
    except ErroSintatico:
        return ERRO_SINTATICO
    except ZeroDivisionError:
        return DIVISAO_POR_ZERO


def rodar(titulo, casos):
    """Roda os casos, imprime a tabela e devolve quantos falharam."""
    print(titulo)
    print(f'  {"Entrada":<20} {"Esperado":<18} {"Obtido":<18} Situação')
    falhas = 0
    for entrada, esperado in casos:
        obtido = resultado(entrada)
        ok = str(obtido) == str(esperado)  # compara como a calculadora imprime
        if not ok:
            falhas += 1
        situacao = 'OK' if ok else 'FALHOU'
        print(f'  {entrada:<20} {esperado!s:<18} {obtido!s:<18} {situacao}')
    print()
    return falhas


def main():
    falhas = rodar('Exemplos do enunciado', EXEMPLOS_DO_ENUNCIADO)
    falhas += rodar('Casos extras', CASOS_EXTRAS)
    total = len(EXEMPLOS_DO_ENUNCIADO) + len(CASOS_EXTRAS)
    if falhas:
        print(f'{falhas} de {total} testes falharam.')
        sys.exit(1)
    print(f'Todos os {total} testes passaram.')


if __name__ == '__main__':
    main()
