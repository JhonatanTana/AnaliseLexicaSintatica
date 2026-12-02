"""
Analisador LÉXICO da calculadora (ply.lex).

Recebe o texto de uma expressão e o divide em tokens:

    NUMERO      inteiro (42) ou decimal (3.14)
    MAIS  +     MENOS  -     VEZES  *     DIVIDIDO  /
    ABRE_PAR (  FECHA_PAR )

Espaços e tabulações são ignorados. Qualquer outro caractere é erro
léxico, e a mensagem informa qual foi o caractere inesperado.
"""
import ply.lex as lex


class ErroLexico(Exception):
    """Caractere que não começa nenhum token."""

    def __init__(self, caractere, posicao):
        self.caractere = caractere
        self.posicao = posicao  # índice na linha, começando em 0
        super().__init__(
            f'caractere inesperado {caractere!r} na coluna {posicao + 1}')


# Nomes de todos os tokens. O ply.yacc também usa esta lista.
tokens = (
    'NUMERO',
    'MAIS',
    'MENOS',
    'VEZES',
    'DIVIDIDO',
    'ABRE_PAR',
    'FECHA_PAR',
)

# Tokens simples: t_NOME = expressão regular do token
t_MAIS = r'\+'
t_MENOS = r'-'
t_VEZES = r'\*'
t_DIVIDIDO = r'/'
t_ABRE_PAR = r'\('
t_FECHA_PAR = r'\)'

# Caracteres descartados entre um token e outro
t_ignore = ' \t'


# Token com ação: a expressão regular fica na docstring da função.
# Aceita 7 ou 2.5 (decimal com ponto) e converte o texto em número.
def t_NUMERO(t):
    r'\d+(\.\d+)?'
    t.value = float(t.value) if '.' in t.value else int(t.value)
    return t


# Chamada quando nenhuma regra reconhece o caractere atual.
def t_error(t):
    raise ErroLexico(t.value[0], t.lexpos)


# Monta o analisador léxico a partir das regras t_ deste arquivo
lexer = lex.lex()
