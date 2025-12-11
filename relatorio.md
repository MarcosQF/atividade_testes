# Relatório de Teste de Software

### 1. Identificação do programa testado

O programa testado é uma função Python chamada `identifier_is_valid`, que valida uma string de acordo com as seguintes regras:
- O comprimento deve estar entre 1 e 6 caracteres, inclusive.
- O primeiro caractere deve ser uma letra.
- A string deve conter apenas caracteres alfanuméricos (letras e números).

A função utiliza uma classe auxiliar `Validation` para retornar mensagens padronizadas de sucesso ou falha, indicando o motivo da invalidação quando aplicável.

### 2. Seleção de dados de teste

O processo adotado para a seleção dos dados de teste foi baseado em técnicas de teste de caixa-preta, focando nas especificações de entrada da função para garantir que todos os cenários de validação, tanto válidos quanto inválidos, fossem cobertos de forma eficiente.

#### 2.1 Critérios utilizados

Para este projeto, foram utilizados os critérios de Particionamento em Classes de Equivalência e Análise de Valor Limite.

##### 2.1.1 Particionamento em classes de equivalência

**Definição:** Esta técnica consiste em dividir os dados de entrada de um programa em partições ou "classes" de dados que são considerados equivalentes. A teoria é que, se um caso de teste de uma partição revela um erro, os outros casos da mesma partição provavelmente revelarão o mesmo erro. Assim, testa-se apenas um valor de cada classe.

**Processo de Identificação:** As classes foram identificadas a partir das regras de validação da função:

1.  **Validação de Comprimento:**
    * **Classe Válida 1 (CV1):** Comprimento entre 1 e 6. (ex: "Ab123")
    * **Classe Inválida 1 (CI1):** Comprimento menor que 1. (ex: "")
    * **Classe Inválida 2 (CI2):** Comprimento maior que 6. (ex: "A123456")

2.  **Validação do Primeiro Caractere:**
    * **Classe Válida 2 (CV2):** O primeiro caractere é uma letra. (ex: "Teste")
    * **Classe Inválida 3 (CI3):** O primeiro caractere não é uma letra. (ex: "123456")

3.  **Validação de Conteúdo:**
    * **Classe Válida 3 (CV3):** Todos os caracteres são alfanuméricos. (ex: "Valid1")
    * **Classe Inválida 4 (CI4):** Contém caracteres não alfanuméricos. (ex: "A+-*")

##### 2.1.2 Análise de valor limite

**Definição:** Esta técnica é um complemento ao particionamento de equivalência. Ela foca em testar os valores nas "fronteiras" ou "limites" das classes de equivalência, pois a experiência mostra que erros de programação ocorrem com mais frequência nos limites dos intervalos de entrada.

**Processo de Identificação:** A análise foi aplicada principalmente à regra de comprimento (`1 <= len <= 6`):

* **Limite Inferior:**
    * Abaixo do limite: 0 (CI1)
    * No limite: 1 (CV1)
* **Limite Superior:**
    * No limite: 6 (CV1)
    * Acima do limite: 7 (CI2)

##### 2.1.3 Lista final de casos de teste gerados

A tabela abaixo combina os critérios para gerar a lista final de casos de teste implementados, identificando quais classes são cobertas por cada um.

| Dado de Teste | Classes Atingidas | Análise de Valor Limite | Descrição do Teste |
| :--- | :--- | :--- | :--- |
| `"Ab123"` | CV1, CV2, CV3 | Comprimento 5 (dentro dos limites) | Teste de um identificador válido. |
| `""` | CI1 | Comprimento 0 (abaixo do limite inferior) | Teste de identificador com tamanho menor que 1. |
| `"A123456"` | CI2, CV2, CV3 | Comprimento 7 (acima do limite superior) | Teste de identificador com tamanho maior que 6. |
| `"123456"` | CV1, CI3, CV3 | - | Teste de identificador que não começa com letra. |
| `"A+-*"` | CV1, CV2, CI4 | - | Teste de identificador com caracteres não alfanuméricos. |

### 3. Implementação dos casos de teste (Github)

### 4. Relatório de execução de testes

Os testes foram executados utilizando o `pytest` a partir da linha de comando no diretório raiz do projeto. Para obter um relatório detalhado de cada teste executado, foi utilizada a flag `-v` (verbose).

**Comando de Execução:**
```bash
pytest -v
```

**Resultado da Execução (Verbose):**

A execução do comando produziu a seguinte saída no terminal, confirmando que todos os 5 casos de teste foram executados e passaram com sucesso.

```diff
=============================================================== test session starts ===============================================================
platform linux -- Python 3.13.7, pytest-8.4.2, pluggy-1.6.0 -- /home/marcosq/.cache/pypoetry/virtualenvs/atividade-testes-tE06ZNFC-py3.13/bin/python
cachedir: .pytest_cache
rootdir: /home/marcosq/git/atividade_testes
configfile: pyproject.toml
collected 5 items

+ tests/test_identifier.py::test_identifier_must_return_valid PASSED                                                                              [ 20%]
+ tests/test_identifier.py::test_identifier_invalid_len_lower_then_1 PASSED                                                                       [ 40%]
+ tests/test_identifier.py::test_identifier_invalid_len_bigger_then_6 PASSED                                                                      [ 60%]
+ tests/test_identifier.py::test_identifier_invalid_does_not_start_with_alpha PASSED                                                              [ 80%]
+ tests/test_identifier.py::test_identifier_invalid_not_alpha_or_num PASSED                                                                       [100%]

================================================================ 5 passed in 0.01s ================================================================
```
