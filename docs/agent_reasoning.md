# Exemplo de Raciocínio ReAct do Agente

Este documento ilustra como o agente raciocina passo a passo (padrão ReAct)
ao gerar testes para `examples/math_utils.py`.

---

## Trace de Execução (modo --verbose)

```
Question: Gerar testes pytest para: examples/math_utils.py
          Salvar em: generated_tests/test_math_utils.py

Thought: Primeiro preciso ler o conteúdo do arquivo para entender o que será testado.

Action: read_python_file
Action Input: examples/math_utils.py
Observation:
"""
def soma(a, b): return a + b
def divisao(a, b):
    if b == 0: raise ValueError("Divisão por zero não é permitida")
    return a / b
...
"""

Thought: Agora vou extrair as assinaturas das funções para planejar os casos de teste.

Action: extract_function_signatures
Action Input: [conteúdo do arquivo]
Observation:
FUNCTION: soma(a, b)
FUNCTION: subtracao(a, b)
FUNCTION: divisao(a, b)
  docstring: Return the division of a by b. Raises ValueError if b is zero.
FUNCTION: potencia(base, expoente)
FUNCTION: media(numeros)
FUNCTION: fatorial(n)

Thought: Tenho todas as funções. Vou gerar testes completos cobrindo:
- Casos felizes para cada função
- Casos de borda (zero, negativos, floats)
- Exceções (divisao por zero, lista vazia, tipo inválido)
- @pytest.mark.parametrize onde há múltiplos casos similares

Action: validate_python_syntax
Action Input: [código gerado]
Observation: VALID

Thought: Sintaxe válida. Vou salvar o arquivo.

Action: write_test_file
Action Input: test_code=[código gerado], output_path=generated_tests/test_math_utils.py
Observation: SUCCESS: Test file written (2847 characters)

Thought: Arquivo salvo. Vou verificar se o pytest consegue coletar os testes.

Action: dry_run_pytest
Action Input: generated_tests/test_math_utils.py
Observation:
COLLECTION OK:
collected 28 items
  test_math_utils.py::test_soma_dois_positivos
  test_math_utils.py::test_soma_dois_negativos
  ...

Thought: Todos os 28 testes foram coletados com sucesso.

Final Answer: SAVED: generated_tests/test_math_utils.py (28 testes coletados)
```

---

## Por que o Padrão ReAct?

O padrão **ReAct** (Reasoning + Acting) foi introduzido no paper
["ReAct: Synergizing Reasoning and Acting in Language Models"](https://arxiv.org/abs/2210.03629).

Diferente de uma chamada direta ao LLM, o ReAct:

| Chamada Direta | ReAct Agent |
|----------------|-------------|
| Envia o código e pede os testes | Raciocina sobre cada etapa |
| Sem verificação de qualidade | Valida sintaxe antes de salvar |
| Sem retry automático | Pode corrigir erros e tentar novamente |
| Sem acesso a ferramentas | Usa tools reais (leitura, escrita, pytest) |

## Ferramentas Disponíveis

| Tool | Quando o agente usa |
|------|---------------------|
| `read_python_file` | Para ler o arquivo-fonte |
| `extract_function_signatures` | Para listar funções e planejar testes |
| `validate_python_syntax` | Para verificar o código gerado antes de salvar |
| `write_test_file` | Para persistir o arquivo final |
| `dry_run_pytest` | Para confirmar que pytest consegue coletar os testes |
