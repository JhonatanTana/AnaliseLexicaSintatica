# Calculadora de expressões com PLY

Calculadora de expressões aritméticas com análise léxica (`ply.lex`) e
análise sintática (`ply.yacc`). Lê uma expressão por linha e imprime o
resultado, ou a mensagem de erro léxico ou sintático.

## Requisitos

- Python 3 (testado no 3.13)
- PLY 3.11: `pip install ply` (no Windows: `py -m pip install ply`)

## Como usar

```
python calculadora.py                 # modo interativo, uma expressão por linha
python calculadora.py exemplos.txt    # roda as expressões do arquivo
python testes.py                      # confere os exemplos do enunciado e casos extras
python passo_a_passo.py "2 + 3 * 4"   # mostra pilha, shift e reduce de uma expressão
```

No modo interativo, saia com Ctrl+D (Linux/macOS) ou Ctrl+Z e Enter (Windows).

Exemplo:

```
calc> 2 + 3 * 4
14
calc> 2 + * 3
Erro sintático: token inesperado '*' (VEZES) na coluna 5
  2 + * 3
      ^
calc> 2 $ 3
Erro léxico: caractere inesperado '$' na coluna 3
  2 $ 3
    ^
```

## Arquivos

| Arquivo | Conteúdo |
| --- | --- |
| `lexico.py` | Analisador léxico: lista de tokens, expressões regulares, `t_NUMERO` e `t_error` |
| `sintatico.py` | Analisador sintático: funções `p_` (a gramática), tabela `precedence` e `p_error` |
| `calculadora.py` | Programa principal: lê as linhas, chama o parser e mostra o resultado ou o erro |
| `testes.py` | Os 7 exemplos do enunciado e 10 casos extras |
| `passo_a_passo.py` | Mostra a análise do `ply.yacc` passo a passo (pilha, entrada e ação) |
| `exemplos.txt` | As expressões da tabela do enunciado |

Na primeira execução, o `ply.yacc` gera dois arquivos ao lado de `sintatico.py`:

- `parsetab.py`: as tabelas LALR salvas, para não recalcular a cada execução;
- `parser.out`: a gramática numerada e todos os estados do autômato, com as
  ações de cada um. As linhas com `!` são as opções descartadas pela tabela de
  precedência.
