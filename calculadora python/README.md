# Calculadora em Python

Uma calculadora simples com interface gráfica, feita em Python usando [FreeSimpleGUI](https://github.com/spyoungtech/FreeSimpleGUI).

![Python](https://img.shields.io/badge/Python-3.x-blue)
![FreeSimpleGUI](https://img.shields.io/badge/GUI-FreeSimpleGUI-orange)

## Funcionalidades

- Operações básicas: soma (`+`), subtração (`-`), multiplicação (`X`) e divisão (`/`)
- Cálculo de porcentagem (`%`)
- Botão de apagar (`⌫`) para corrigir dígitos um a um
- Suporte a números decimais (vírgula como separador, padrão brasileiro)
- Contas encadeadas: dá pra continuar operando em cima do resultado sem precisar limpar
- Tratamento de erros (ex: divisão por zero não trava o programa)
- Interface escura, com botões coloridos por categoria (números, operadores, limpar e igual)

## Pré-requisitos

- Python 3.8 ou superior
- Biblioteca `FreeSimpleGUI`

## Instalação

1. Clone ou baixe este repositório.
2. Instale a dependência:

```bash
pip install FreeSimpleGUI
```

> **Nota:** este projeto usa `FreeSimpleGUI`, um fork gratuito e mantido pela comunidade do antigo `PySimpleGUI` (que deixou de ser open-source). Não instale o `PySimpleGUI` original — ele não é mais compatível com este código sem pagamento.

## Como usar

Execute o arquivo principal:

```bash
python calculadora.py
```

No Mac/Linux, use `python3` no lugar de `python` caso necessário.

## Como usar 

| Botão | Função |
|---|---|
| `0-9` | Digita o número |
| `,` | Separador decimal |
| `+` `-` `X` `/` | Escolhe a operação |
| `%` | Transforma o número atual em porcentagem |
| `⌫` | Apaga o último dígito digitado |
| `=` | Calcula o resultado |
| `Limpar` | Zera a calculadora |

## Estrutura do projeto

```
calculadora python/
├── calculadora.py   # Código principal
└── README.md        # Este arquivo
```

## Tecnologias

- **Python** — linguagem principal
- **FreeSimpleGUI** — biblioteca para a interface gráfica

## Problemas conhecidos / Limitações

- Ainda não há suporte para entrada via teclado físico (só pelos botões na tela).
- Sem histórico persistente de cálculos anteriores (o histórico some ao fechar o programa).

## Contribuindo

Sugestões e melhorias são bem-vindas! Sinta-se à vontade para abrir uma *issue* ou enviar um *pull request*.

## Licença

Este projeto é de uso livre para fins de estudo e prática.