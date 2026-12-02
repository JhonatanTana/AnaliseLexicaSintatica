"""
Mostra, passo a passo, a análise que o ply.yacc faz de uma expressão:
as pilhas, a entrada que falta ler e a ação de cada passo (shift,
reduce, aceita ou erro). No fim, lista as funções p_ chamadas em cada
reduce, com os valores de p[1], p[2], ... e o p[0] calculado.

Uso:
    python passo_a_passo.py                analisa 2 + 3 * 4
    python passo_a_passo.py "10 - 4 - 3"   analisa outra expressão

Não existe outro parser aqui: quem analisa é o próprio ply.yacc.
Ao chamar parser.parse(..., debug=registro), o PLY avisa o objeto
'registro' a cada passo (são as mesmas mensagens que debug=True
imprimiria). O registro só olha as pilhas do parser nesses momentos
(parser.statestack e parser.symstack) e monta as tabelas.
"""
import sys

from lexico import ErroLexico, lexer
from sintatico import ErroSintatico, parser


class RegistroDePassos:
    """Recebe as mensagens de depuração do ply.yacc e anota cada passo."""

    def __init__(self, tokens):
        self.tokens = tokens     # todos os tokens da expressão, em ordem
        self.lidos = 0           # quantos tokens já foram empilhados (shift)
        self.passos = []         # linhas da tabela de passos
        self.chamadas = []       # funções p_ chamadas nos reduces
        self.regras = {regra.str: regra for regra in parser.productions}
        self.reduce_pendente = None
        self.estados = ''
        self.pilha = []

    # ---- métodos que o ply.yacc chama durante parser.parse() ----

    def debug(self, mensagem, *args, **kwargs):
        if mensagem.startswith('Stack'):  # começo de um passo
            self._ler_pilhas()
        elif mensagem.startswith('Action : Shift'):
            self._anotar(f'shift {self.tokens[self.lidos].type}')
            self.lidos += 1

    def info(self, mensagem, *args, **kwargs):
        if mensagem.startswith('Action : Reduce'):
            regra = self.regras[args[0]]
            self._anotar(f'reduce {regra.str}')
            valores = [valor for _, valor in self.pilha[-regra.len:]]
            self.reduce_pendente = (len(self.passos), regra.func, valores)
        elif mensagem.startswith('Done'):
            self._anotar('aceita')

    def error(self, mensagem, *args, **kwargs):
        if mensagem.startswith('Error'):
            if self.lidos < len(self.tokens):
                proximo = self.tokens[self.lidos].type
            else:
                proximo = '$'  # a entrada acabou
            estado = parser.statestack[-1]
            self._anotar(
                f'erro: estado {estado} não tem ação para {proximo} -> p_error')

    def warning(self, mensagem, *args, **kwargs):
        pass

    critical = warning

    # ---- montagem das tabelas ----

    def _ler_pilhas(self):
        if self.reduce_pendente:  # o reduce anterior terminou: o topo é o p[0]
            passo, funcao, valores = self.reduce_pendente
            self.chamadas.append(
                (passo, funcao, valores, parser.symstack[-1].value))
            self.reduce_pendente = None
        self.estados = ' '.join(str(estado) for estado in parser.statestack)
        self.pilha = [(simbolo.type, getattr(simbolo, 'value', None))
                      for simbolo in parser.symstack[1:]]

    def _anotar(self, acao):
        simbolos = ' '.join(['$'] + [tipo for tipo, _ in self.pilha])
        restante = [str(token.value) for token in self.tokens[self.lidos:]]
        entrada = ' '.join(restante + ['$'])
        self.passos.append((self.estados, simbolos, entrada, acao))


def imprimir_tabela(titulos, linhas):
    """Imprime uma tabela simples com colunas alinhadas."""
    larguras = [max(len(str(celula)) for celula in coluna)
                for coluna in zip(titulos, *linhas)]

    def formatar(linha):
        celulas = (str(c).ljust(w) for c, w in zip(linha, larguras))
        return '  '.join(celulas).rstrip()

    print(formatar(titulos))
    print(formatar(['-' * largura for largura in larguras]))
    for linha in linhas:
        print(formatar(linha))


def main():
    expressao = sys.argv[1] if len(sys.argv) > 1 else '2 + 3 * 4'
    print(f'Expressão: {expressao}')

    # 1. Análise léxica completa, só para mostrar os tokens e a coluna Entrada
    lexer.input(expressao)
    try:
        tokens = list(lexer)
    except ErroLexico as erro:
        print(f'Erro léxico: {erro}')
        return
    print('Tokens:    ' + '  '.join(f'{t.type}({t.value})' for t in tokens))
    print()

    # 2. Análise sintática feita pelo ply.yacc, com o registro ouvindo
    registro = RegistroDePassos(tokens)
    try:
        valor = parser.parse(expressao, lexer=lexer, debug=registro)
        final = f'Resultado: {valor}'
    except ErroSintatico as erro:
        final = f'Erro sintático: {erro}'
    except ZeroDivisionError:
        final = 'Erro: divisão por zero'

    imprimir_tabela(
        ('Passo', 'Pilha de estados', 'Pilha de símbolos', 'Entrada', 'Ação'),
        [(numero, *passo) for numero, passo in enumerate(registro.passos, 1)])

    if registro.chamadas:
        print('\nAções semânticas (função p_ chamada em cada reduce):')
        imprimir_tabela(
            ('Passo', 'Função', 'Recebe', 'Devolve'),
            [(passo, funcao,
              '  '.join(f'p[{i}]={v!r}' for i, v in enumerate(valores, 1)),
              f'p[0]={p0!r}')
             for passo, funcao, valores, p0 in registro.chamadas])

    print('\n' + final)


if __name__ == '__main__':
    main()
