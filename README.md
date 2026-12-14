# Python para Iniciantes

Bem-vindo(a) ao repositório oficial de códigos do curso **Python para Iniciantes**!

📺 **Assista às aulas no YouTube:** [Playlist completa do curso](https://youtube.com/playlist?list=PLa98-pZxKadA)

Este curso foi pensado para quem **nunca programou na vida**. Com aulas curtas e diretas (**5 a 10 minutos** cada, **1 assunto por aula**), você vai sair do zero absoluto — do seu primeiro `print()` — até dominar Programação Orientada a Objetos (POO), *type hints*, consumo de APIs com `httpx`, testes automatizados com `pytest` e versionamento com Git e GitHub.

Ao concluir os 12 módulos, você terá uma base sólida para seguir para o próximo passo: o curso **FastAPI na prática com Python**.

---

## Sobre o curso

- **Público-alvo:** iniciantes absolutos em programação.
- **Estrutura:** 12 módulos · 55 aulas curtas (1 tema por aula).
- **Metodologia:** explicação breve → prática no código → exercícios de fixação.
- **Prática real:** exemplos guiados, exercícios com gabarito, **4 mini-projetos** e **1 projeto final integrador** (`personal-finance-cli`).
- **Ferramentas utilizadas:** **Python 3.12+** e **VS Code** desde o início. Ambientes virtuais (`venv`), `pip` e `Git`/`GitHub` são introduzidos no Módulo 09, após você dominar os fundamentos da linguagem.

---

## Como usar este repositório

Nas aulas práticas, cada pasta de aula contém uma subpasta `codigo/` com três arquivos para apoiar o seu aprendizado:

- `exemplo.py`: o código desenvolvido durante a aula.
- `exercicios.py`: enunciados comentados para você praticar por conta própria.
- `gabarito.py`: soluções comentadas e executáveis para conferir após tentar resolver os exercícios.

> **Sobre o idioma do código:** nos **Módulos 01 a 11**, variáveis, funções, classes e arquivos usam **português sem acentos** em `snake_case` (ex.: `calcular_media`, `saldo_atual`), para que você foque na lógica sem travar no inglês. No **Módulo 12 (Projeto Final)**, fazemos a transição para a convenção internacional em inglês (`Transaction`, `Wallet`, `add_transaction`), mantendo comentários e mensagens de terminal em português.

---

## Grade Completa do Curso (12 Módulos · 55 Aulas)

### Módulo 01 — Primeiros Passos
| Aula | Tema | Tipo |
|---|---|---|
| 01 | O que é Python, onde é usado e prévia do projeto final | Conceito + Demo |
| 02 | Instalando o Python 3.12+ (Windows, Linux e macOS) | Setup |
| 03 | Configurando o VS Code para Python | Setup |
| 04 | Primeiro programa: `print()` e comentários | Prática + Exercícios |
| 05 | Lendo erros no terminal sem pânico (`traceback`) | Prática + Exercícios |

### Módulo 02 — Variáveis, Tipos e Entrada de Dados
| Aula | Tema | Tipo |
|---|---|---|
| 06 | Variáveis e nomes (`snake_case`) | Prática + Exercícios |
| 07 | Textos (`str`) e f-strings | Prática + Exercícios |
| 08 | Inteiros (`int`) e decimais (`float`) | Prática + Exercícios |
| 09 | Operadores aritméticos (`+`, `-`, `*`, `/`, `//`, `%`, `**`) | Prática + Exercícios |
| 10 | Booleanos (`bool`) e `None` | Prática + Exercícios |
| 11 | Entrada com `input()` e conversão de tipos (`int`, `float`, `str`) | Prática + Exercícios |
| 12 | **Mini-projeto 1:** Calculadora de orçamento mensal no terminal | Mini-projeto |

### Módulo 03 — Decisões / Condicionais
| Aula | Tema | Tipo |
|---|---|---|
| 13 | Operadores de comparação (`==`, `!=`, `>`, `<`, `>=`, `<=`) | Prática + Exercícios |
| 14 | Condicionais `if`, `elif`, `else` e indentação | Prática + Exercícios |
| 15 | Operadores lógicos (`and`, `or`, `not`) | Prática + Exercícios |

### Módulo 04 — Repetições / Loops
| Aula | Tema | Tipo |
|---|---|---|
| 16 | Laço `while` | Prática + Exercícios |
| 17 | Laço `for` com `range()` | Prática + Exercícios |
| 18 | Controlando laços com `break` e `continue` | Prática + Exercícios |
| 19 | **Mini-projeto 2:** Jogo de adivinhação de número com tentativas limitadas | Mini-projeto |

### Módulo 05 — Estruturas de Dados
| Aula | Tema | Tipo |
|---|---|---|
| 20 | Listas (`list`): criação, índices e *slicing* | Prática + Exercícios |
| 21 | Métodos essenciais de listas (`append`, `remove`, `pop`, `sort`, `len`) e `for` | Prática + Exercícios |
| 22 | Tuplas (`tuple`) e desempacotamento | Prática + Exercícios |
| 23 | Dicionários (`dict`): chaves, valores e métodos (`get`, `items`, `keys`, `values`) | Prática + Exercícios |
| 24 | Conjuntos (`set`): valores únicos e checagem rápida | Prática + Exercícios |
| 25 | *List comprehension*: listas curtas e legíveis em uma linha | Prática + Exercícios |
| 26 | **Mini-projeto 3:** Lista de tarefas (To-Do) no terminal | Mini-projeto |

### Módulo 06 — Funções e Type Hints
| Aula | Tema | Tipo |
|---|---|---|
| 27 | Funções com `def` e parâmetros | Prática + Exercícios |
| 28 | Retornando valores com `return` (diferença entre `return` e `print`) | Prática + Exercícios |
| 29 | Parâmetros com valor padrão e argumentos nomeados | Prática + Exercícios |
| 30 | Escopo de variáveis (local vs global) | Prática + Exercícios |
| 31 | *Type hints* básicos (`int`, `str`, `list[str]`, `str | None`) | Prática + Exercícios |

### Módulo 07 — Strings, Arquivos e JSON
| Aula | Tema | Tipo |
|---|---|---|
| 32 | Métodos essenciais de strings (`strip`, `lower`, `split`, `replace`, `join`) | Prática + Exercícios |
| 33 | Lendo e escrevendo arquivos de texto com `with open()` e `pathlib.Path` | Prática + Exercícios |
| 34 | Salvando e lendo dados estruturados em JSON (`json.load` e `json.dump`) | Prática + Exercícios |
| 35 | **Mini-projeto 4:** Agenda de contatos salva em arquivo JSON | Mini-projeto |

### Módulo 08 — Tratamento de Erros e Debugging
| Aula | Tema | Tipo |
|---|---|---|
| 36 | Tratando exceções com `try` e `except` (erros específicos) | Prática + Exercícios |
| 37 | `else`, `finally` e lançando erros com `raise` | Prática + Exercícios |
| 38 | Depurando código passo a passo no Debugger do VS Code | Prática |

### Módulo 09 — Módulos, Ambientes Virtuais e Git
| Aula | Tema | Tipo |
|---|---|---|
| 39 | Organizando o código em vários arquivos (`import`) | Prática + Exercícios |
| 40 | Biblioteca padrão do dia a dia (`datetime`, `random`, `pathlib`) | Prática + Exercícios |
| 41 | Ambiente virtual (`venv`), `pip` e `requirements.txt` | Prática (Windows, Linux e macOS) |
| 42 | Git na prática (`init`, `status`, `add`, `commit` e `.gitignore`) | Prática |
| 43 | GitHub na prática (`push` e organização por branches) | Prática |

### Módulo 10 — Programação Orientada a Objetos (POO) Essencial
| Aula | Tema | Tipo |
|---|---|---|
| 44 | Classes, objetos e o método `__init__` | Prática + Exercícios |
| 45 | Métodos, atributos e `__str__` / `__repr__` | Prática + Exercícios |
| 46 | `dataclasses`: classes de dados modernas sem código repetitivo | Prática + Exercícios |
| 47 | Composição e herança simples (quando escolher cada uma) | Prática + Exercícios |

### Módulo 11 — Consumindo APIs com `httpx` e Testes com `pytest`
| Aula | Tema | Tipo |
|---|---|---|
| 48 | Como funciona uma API HTTP e respostas JSON | Conceito + Demo |
| 49 | Consumindo uma API pública com `httpx` (`GET`, params, timeout e erros) | Prática + Exercícios |
| 50 | Primeiros testes automatizados com `pytest` | Prática + Exercícios |
| 51 | Testando exceções (`pytest.raises`) e isolando APIs (`monkeypatch`) | Prática + Exercícios |

### Módulo 12 — Projeto Final: `personal-finance-cli`
*(Transição para identificadores em inglês no código, mantendo comentários e interface de terminal em português.)*
| Aula | Tema | Tipo |
|---|---|---|
| 52 | Setup (`venv`, Git, convenção em inglês) e modelo `Transaction` (`dataclass` + *type hints*) | Projeto Final |
| 53 | Classe `Wallet` (receitas, despesas, saldo, filtros) e persistência JSON | Projeto Final |
| 54 | Conversão de moedas via API pública Frankfurter com `httpx` + menu CLI | Projeto Final |
| 55 | Suíte de testes com `pytest`, publicação no GitHub e próximos passos (FastAPI) | Projeto Final + Encerramento |

---

## Projetos Práticos do Curso

1. **Mini-projeto 1 (Aula 12):** Calculadora de orçamento mensal no terminal — consolida variáveis, tipos numéricos, `input()` e f-strings.
2. **Mini-projeto 2 (Aula 19):** Jogo de adivinhação de número — consolida condicionais (`if`/`elif`/`else`) e laços (`while`/`for`/`break`).
3. **Mini-projeto 3 (Aula 26):** Lista de tarefas (To-Do) no terminal — consolida listas, dicionários e laços de menu.
4. **Mini-projeto 4 (Aula 35):** Agenda de contatos salva em JSON — consolida funções, strings e persistência em arquivos.
5. **Projeto Final (Aulas 52 a 55 — `personal-finance-cli`):** Gerenciador de Finanças Pessoais no terminal reunindo POO (`dataclass` e classes), *type hints*, persistência em JSON, conversão de moedas em tempo real com `httpx` (API pública Frankfurter), suíte de testes com `pytest` e versionamento com Git/GitHub.
