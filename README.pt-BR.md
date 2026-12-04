# TaskTrackerCLI

[Read in English](README.md)

Aplicação de linha de comando para gerenciar tarefas. As tarefas ficam salvas em um arquivo JSON e podem ser adicionadas, atualizadas, excluídas, marcadas como em andamento ou concluídas e listadas por status.

## Requisitos

- Python 3.13 ou mais recente
- [uv](https://docs.astral.sh/uv/)

## Instalação

1. Instale o uv:

   | Sistema | Comando |
   | --- | --- |
   | Linux / macOS | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
   | Windows (PowerShell) | `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 \| iex"` |

2. Clone o repositório e instale o projeto:

   ```sh
   git clone https://github.com/CaioRomano/TaskTrackerCLI.git
   cd TaskTrackerCLI
   uv sync
   ```

   O `uv sync` cria o ambiente virtual em `.venv`, instala o projeto nele e, se necessário, baixa o Python 3.13.

## Uso

Todo comando começa com `task-cli`:

```sh
uv run tasktrackercli task-cli <comando> [argumentos]
```

| Comando | O que faz | Exemplo |
| --- | --- | --- |
| `add <descrição>` | Adiciona uma tarefa com o status `todo` | `task-cli add "Comprar leite"` |
| `update <id> <descrição>` | Altera a descrição de uma tarefa | `task-cli update 1 "Comprar pão"` |
| `delete <id>` | Exclui uma tarefa | `task-cli delete 1` |
| `mark-in-progress <id>` | Marca uma tarefa como `in-progress` | `task-cli mark-in-progress 1` |
| `mark-done <id>` | Marca uma tarefa como `done` | `task-cli mark-done 1` |
| `list` | Lista todas as tarefas | `task-cli list` |
| `list <status>` | Lista apenas as tarefas com o status informado: `todo`, `in-progress` ou `done` | `task-cli list done` |

### Estrutura de uma tarefa

As tarefas ficam em `src/tasktrackercli/tasks.json`, que é criado na primeira execução e ignorado pelo Git. Cada tarefa tem estes campos:

| Campo | Tipo | Descrição |
| --- | --- | --- |
| `id` | `int` | Identificador único, gerado automaticamente |
| `description` | `str` | Descrição da tarefa |
| `status` | `str` | `todo`, `in-progress` ou `done` |
| `createdAt` | `str` | Data e hora em que a tarefa foi criada |
| `modifiedAt` | `str` | Data e hora da última alteração |

Exemplo de uma tarefa:

```json
{
    "id": 1,
    "description": "Comprar leite",
    "status": "todo",
    "createdAt": "2026-12-04 14:32:10.123456",
    "modifiedAt": "2026-12-04 14:32:10.123456"
}
```

## Formas de executar

A aplicação pode ser iniciada de três formas. Todas executam a mesma função `main()`.

| Forma | Comando | Como funciona |
| --- | --- | --- |
| Script | `uv run tasktrackercli task-cli list` | Usa o script `tasktrackercli` definido no `pyproject.toml`. |
| Módulo | `uv run python -m tasktrackercli task-cli list` | Executa o pacote pelo `__main__.py`, sem precisar do caminho de nenhum arquivo. |
| Arquivo | `uv run python src/tasktrackercli/main.py task-cli list` | Executa o `main.py` diretamente. |

É o `__main__.py` que permite executar o pacote com `python -m`: o Python roda esse arquivo quando o pacote é chamado como módulo, e ele chama `main()`.

```python
from tasktrackercli.main import main


if __name__ == '__main__':
    main()
```

### Executando sem `uv run`

Com `uv run`, os comandos são os mesmos no Windows e no Linux. Para chamar a aplicação diretamente, ative antes o ambiente virtual:

| Sistema | Ativar o ambiente |
| --- | --- |
| Linux / macOS | `source .venv/bin/activate` |
| Windows (PowerShell) | `.venv\Scripts\Activate.ps1` |
| Windows (cmd) | `.venv\Scripts\activate.bat` |

Depois, execute, por exemplo:

```sh
tasktrackercli task-cli list
python -m tasktrackercli task-cli list
```

## Testes

Os testes usam o [`unittest`](https://docs.python.org/pt-br/3/library/unittest.html), da biblioteca padrão do Python, então não é preciso instalar nenhuma dependência extra.

Rode todos os testes a partir da raiz do projeto:

```sh
uv run python -m unittest
```

O `unittest` encontra todos os arquivos `test_*.py` dentro de `tests/`. Outras opções úteis:

```sh
# Mostra o nome de cada teste
uv run python -m unittest -v

# Roda um único módulo de testes
uv run python -m unittest tests.unit.cli.test_cli
```

Os testes do repositório usam um arquivo próprio, `tests/tasks.json`, criado antes de cada teste e apagado depois dele. Assim, suas tarefas reais nunca são alteradas.

| Pasta | O que testa |
| --- | --- |
| `tests/unit/cli` | Leitura dos argumentos, incluindo comandos e argumentos inválidos |
| `tests/unit/commands` | Handlers dos comandos e o registro de comandos |
| `tests/unit/repository` | Leitura e escrita das tarefas no arquivo JSON e formatação das tarefas |

### Integração contínua

A cada push e pull request, o GitHub Actions roda os testes no Windows e no Ubuntu com Python 3.13 (`.github/workflows/ci.yml`).

## Estrutura do projeto

```
src/tasktrackercli/
├── __main__.py       # Permite executar com python -m tasktrackercli
├── main.py           # Ponto de entrada: prepara o repositório e executa o comando
├── constants.py      # Caminho do arquivo JSON e status das tarefas
├── cli/              # Parser dos argumentos
├── commands/         # Handlers e registro dos comandos
└── repository/       # Armazenamento das tarefas no arquivo JSON
tests/
└── unit/             # Testes unitários, uma pasta por pacote
```