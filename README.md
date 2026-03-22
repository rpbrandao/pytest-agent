# 🤖 Pytest Agent — Gerador Automático de Testes com LangChain + Azure OpenAI

> Agente de IA que recebe um arquivo Python como entrada e gera automaticamente testes unitários completos com `pytest`, usando **LangChain** e **Azure OpenAI GPT-4**.

<div align="center">

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-0.2+-1C3C3C?style=flat&logo=chainlink&logoColor=white)
![Azure OpenAI](https://img.shields.io/badge/Azure_OpenAI-GPT--4-0078D4?style=flat&logo=microsoft-azure&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-8.x-0A9EDC?style=flat&logo=pytest&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=flat)

</div>

---

## 📋 Índice

- [Sobre o Projeto](#-sobre-o-projeto)
- [Como Funciona](#-como-funciona)
- [Pré-requisitos](#-pré-requisitos)
- [Instalação](#-instalação)
- [Configuração](#-configuração)
- [Como Usar](#-como-usar)
- [Exemplos](#-exemplos)
- [Estrutura do Projeto](#-estrutura-do-projeto)
- [O que Aprendi](#-o-que-aprendi)

---

## 🎯 Sobre o Projeto

O **Pytest Agent** é um agente de IA que automatiza a criação de testes unitários. Dado qualquer arquivo Python, ele:

1. **Analisa** o código-fonte usando LangChain
2. **Compreende** cada função, seus parâmetros e comportamentos esperados
3. **Gera** um arquivo `test_<nome>.py` completo com pytest
4. **Salva** o arquivo pronto para rodar com `pytest`

### Casos gerados automaticamente

Para cada função identificada, o agente cria:
- Testes de **casos felizes** (entradas válidas e resultado esperado)
- Testes de **casos de borda** (zero, negativos, strings vazias)
- Testes de **exceções** (divisão por zero, tipo inválido)
- Testes com **parametrize** quando aplicável

---

## ⚙️ Como Funciona

```
arquivo.py  →  LangChain Agent  →  Azure OpenAI GPT-4  →  test_arquivo.py
                     │
                     ├── Tool: read_python_file   (lê o arquivo)
                     ├── Tool: extract_functions  (analisa funções)
                     └── Tool: write_test_file    (salva o resultado)
```

O agente usa o padrão **ReAct** (Reasoning + Acting) do LangChain:
- **Raciocina** sobre quais funções existem e quais casos testar
- **Age** chamando ferramentas para ler o código e salvar o resultado
- **Observa** o resultado e refina se necessário

---

## 📦 Pré-requisitos

- Python 3.11+
- Conta Azure com recurso **Azure OpenAI** ativado
- Deployment do modelo **GPT-4** (gpt-4o ou gpt-4-turbo)

---

## 🚀 Instalação

```bash
# 1. Clone o repositório
git clone https://github.com/SEU_USUARIO/pytest-agent.git
cd pytest-agent

# 2. Crie e ative o ambiente virtual
python -m venv venv
source venv/bin/activate        # Linux/macOS
# venv\Scripts\activate         # Windows

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Configure as variáveis de ambiente
cp .env.example .env
# Edite .env com suas credenciais Azure
```

---

## 🔧 Configuração

Crie um arquivo `.env` baseado no `.env.example`:

```env
AZURE_OPENAI_ENDPOINT=https://SEU-RECURSO.openai.azure.com/
AZURE_OPENAI_API_KEY=sua_chave_aqui
AZURE_OPENAI_DEPLOYMENT=gpt-4o
AZURE_OPENAI_API_VERSION=2024-02-15-preview
```

### Como obter as credenciais Azure

1. Acesse [portal.azure.com](https://portal.azure.com)
2. Crie um recurso **Azure OpenAI**
3. Em **Keys and Endpoint**, copie o endpoint e a chave
4. No [Azure AI Studio](https://oai.azure.com), faça o deploy do modelo GPT-4

---

## 📖 Como Usar

### Uso básico

```bash
# Gerar testes para um arquivo
python agent/pytest_agent.py examples/math_utils.py

# Gerar testes e salvar em diretório específico
python agent/pytest_agent.py examples/string_utils.py --output generated_tests/

# Modo verbose (mostra raciocínio do agente)
python agent/pytest_agent.py examples/math_utils.py --verbose
```

### Uso como biblioteca

```python
from agent.pytest_agent import PytestAgent

agent = PytestAgent()
test_code = agent.generate_tests("examples/math_utils.py")
print(test_code)
```

### Rodar os testes gerados

```bash
# Rodar todos os testes gerados
pytest generated_tests/ -v

# Rodar testes de um arquivo específico
pytest generated_tests/test_math_utils.py -v

# Com relatório de cobertura
pytest generated_tests/ --cov=examples --cov-report=term-missing
```

---

## 🧪 Exemplos

### Entrada: `examples/math_utils.py`

```python
def soma(a, b):
    return a + b

def divisao(a, b):
    if b == 0:
        raise ValueError("Divisão por zero não é permitida")
    return a / b
```

### Saída gerada: `generated_tests/test_math_utils.py`

```python
import pytest
from examples.math_utils import soma, divisao

def test_soma_positivos():
    assert soma(2, 3) == 5

def test_soma_negativos():
    assert soma(-1, -2) == -3

def test_soma_com_zero():
    assert soma(0, 5) == 5

@pytest.mark.parametrize("a,b,esperado", [
    (1, 1, 2), (10, 5, 15), (-3, 3, 0),
])
def test_soma_parametrizado(a, b, esperado):
    assert soma(a, b) == esperado

def test_divisao_normal():
    assert divisao(10, 2) == 5.0

def test_divisao_por_zero_levanta_excecao():
    with pytest.raises(ValueError, match="Divisão por zero"):
        divisao(10, 0)
```

---

## 🗂️ Estrutura do Projeto

```
pytest-agent/
├── agent/
│   ├── pytest_agent.py        # Agente principal (LangChain ReAct)
│   ├── tools.py               # Ferramentas do agente
│   └── prompts.py             # System prompt e templates
├── examples/
│   ├── math_utils.py          # Funções matemáticas de exemplo
│   ├── string_utils.py        # Funções de string de exemplo
│   └── bank_account.py        # Classe conta bancária de exemplo
├── generated_tests/
│   ├── test_math_utils.py     # Testes gerados (prontos para rodar)
│   ├── test_string_utils.py
│   └── test_bank_account.py
├── docs/
│   └── agent_reasoning.md     # Exemplo do raciocínio ReAct do agente
├── .env.example
├── requirements.txt
└── README.md
```

---

## 📚 O que Aprendi

### LangChain e Agentes ReAct
- O padrão **ReAct** (Reason + Act) permite que o LLM raciocine antes de agir, criando um loop de pensamento → ação → observação muito mais robusto que chamadas diretas.
- **Tools** são funções Python decoradas que o agente pode chamar autonomamente — a chave é uma boa docstring para que o modelo entenda quando usar cada ferramenta.
- O conceito de **AgentExecutor** do LangChain cuida do loop ReAct automaticamente, incluindo parsing da saída do modelo e chamada das tools.

### Azure OpenAI com LangChain
- A integração usa `AzureChatOpenAI` do `langchain_openai`, que abstrai as diferenças de autenticação e endpoint em relação à API pública.
- Configurar `temperature=0` é essencial para código gerado — respostas determinísticas evitam variações aleatórias na sintaxe Python.
- A opção `response_format={"type": "json_object"}` garante JSON válido quando necessário.

### Prompt Engineering para Geração de Código
- **System prompts especializados**: dizer ao modelo que ele é um "engenheiro de testes sênior" melhora significativamente a qualidade dos testes.
- **Few-shot examples**: incluir um exemplo de input/output no prompt calibra o modelo para o formato exato desejado.
- **Output constraints**: especificar `import pytest` na primeira linha, nomenclatura `test_*`, e cobertura de casos borda/exceções.

### pytest — Boas Práticas
- `@pytest.mark.parametrize` reduz duplicação de código em testes similares.
- `pytest.raises(ExceptionType, match="mensagem")` é mais preciso que apenas `pytest.raises`.
- Fixtures (`@pytest.fixture`) evitam repetição de setup entre testes.
- Nomenclatura descritiva (`test_divisao_por_zero_levanta_excecao`) torna os relatórios de falha autoexplicativos.

---

## 📚 Referências

- [LangChain Agents Docs](https://python.langchain.com/docs/modules/agents/)
- [Azure OpenAI + LangChain](https://python.langchain.com/docs/integrations/llms/azure_openai)
- [ReAct Pattern Paper](https://arxiv.org/abs/2210.03629)
- [pytest Documentation](https://docs.pytest.org/)
- [Azure OpenAI Quickstart](https://learn.microsoft.com/azure/ai-services/openai/quickstart)

---

## 📝 Licença

MIT © 2025
