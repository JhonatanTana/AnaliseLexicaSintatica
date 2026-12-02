"""
Analisador SINTÁTICO da calculadora (ply.yacc).

Cada função p_ é uma regra (produção) da gramática:
  - a docstring traz a regra, no formato   cabeça : corpo
  - o corpo da função é a ação semântica. O yacc a executa quando
    REDUZ por essa regra: p[1], p[2], ... são os valores dos símbolos
    do lado direito, e p[0] recebe o valor do lado esquerdo.

A gramática é ambígua (2 + 3 * 4 teria duas árvores). A tabela
'precedence' diz ao yacc como decidir: * e / antes de + e -, e
operadores do mesmo nível agrupados da esquerda para a direita.
"""
import ply.yacc as yacc

from lexico import tokens  # noqa: F401  (o yacc procura 'tokens' aqui)


class ErroSintatico(Exception):
    """Token que não se encaixa na gramática naquele ponto."""

    def __init__(self, token):
        self.token = token  # None quando a linha acaba antes da hora
        if token is None:
            self.posicao = None
            mensagem = 'fim inesperado da expressão'
        else:
            self.posicao = token.lexpos
            mensagem = (f'token inesperado {token.value!r} ({token.type}) '
                        f'na coluna {token.lexpos + 1}')
        super().__init__(mensagem)


# Precedência, da MENOR para a MAIOR, e associatividade de cada nível
precedence = (
    ('left', 'MAIS', 'MENOS'),
    ('left', 'VEZES', 'DIVIDIDO'),
)


def p_expressao_soma(p):
    'expressao : expressao MAIS expressao'
    p[0] = p[1] + p[3]


def p_expressao_subtracao(p):
    'expressao : expressao MENOS expressao'
    p[0] = p[1] - p[3]


def p_expressao_multiplicacao(p):
    'expressao : expressao VEZES expressao'
    p[0] = p[1] * p[3]


def p_expressao_divisao(p):
    'expressao : expressao DIVIDIDO expressao'
    p[0] = p[1] / p[3]


def p_expressao_parenteses(p):
    'expressao : ABRE_PAR expressao FECHA_PAR'
    p[0] = p[2]


def p_expressao_numero(p):
    'expressao : NUMERO'
    p[0] = p[1]


# Chamada quando o token atual não tem ação na tabela do parser.
# p é o token inesperado, ou None se a entrada acabou antes da hora.
def p_error(p):
    raise ErroSintatico(p)


# Lê as funções p_, os tokens e a precedência deste arquivo e gera as
# tabelas LALR. debug=True grava o parser.out (gramática e estados).
parser = yacc.yacc(debug=True)
