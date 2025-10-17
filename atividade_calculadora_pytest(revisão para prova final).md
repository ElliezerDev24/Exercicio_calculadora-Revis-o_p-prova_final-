#  Atividade Prática – Testes Unitários com Python (usando Pytest)

##  Objetivo
Compreender e aplicar o conceito de **testes unitários** em Python, utilizando o framework **pytest** para validar o funcionamento de uma calculadora modular com múltiplas operações.

---

##  Requisitos

Antes de iniciar, instale o **pytest** e prepare o ambiente de trabalho:

```bash
pip install pytest
```

Crie uma pasta chamada **atividade_calculadora_pytest** contendo os arquivos:

```
atividade_calculadora_pytest/
│
├── calculadora.py
├── test_calculadora.py
└── README.md
```

---

##  Parte 1 – Implementação da Calculadora

No arquivo `calculadora.py`, crie uma classe `Calculadora` com as seguintes funcionalidades:

1. **Soma** de dois números  
2. **Subtração** de dois números  
3. **Multiplicação** de dois números  
4. **Divisão** com tratamento de erro para divisão por zero  
5. **Potenciação** (`a` elevado a `b`)  
6. **Raiz quadrada** (retornar erro se o número for negativo)  
7. **Média** de uma lista de números  
8. **Módulo** (valor absoluto)

Cada método deve retornar o resultado da operação e tratar exceções quando necessário.  
Use mensagens de erro descritivas quando ocorrerem condições inválidas (por exemplo: divisão por zero, raiz negativa, lista vazia etc.).

---

##  Parte 2 – Criando os Testes Unitários

No arquivo `test_calculadora.py`, crie uma estrutura de testes com **pytest**.  

Os testes devem verificar:

1. Se cada operação retorna o resultado correto.  
2. Se as exceções são levantadas corretamente quando necessário.  
3. Se os tipos de retorno são os esperados (ex: `int` ou `float`).  
4. Se a função `media()` funciona com diferentes quantidades de valores.  

>  **Dica:** Utilize o comando `pytest.raises` para testar se um erro é lançado.

**Modelo base sugerido:**

```python
from calculadora import Calculadora
import pytest

calc = Calculadora()

def test_soma():
    pass  # implemente o teste

def test_divisao_por_zero():
    pass  # implemente o teste

# continue criando os demais testes...
```

---

##  Parte 3 – Executando os Testes

Para rodar os testes, abra o terminal dentro da pasta do projeto e digite:

```bash
pytest -v
```

O parâmetro `-v` (verbose) faz com que o pytest exiba os detalhes de cada teste executado.

---

##  Parte 4 – Desafio Extra

1. Adicione uma função chamada `percentual(parte, total)` que retorne a porcentagem correspondente.  
2. Crie um teste que valide se o percentual é calculado corretamente.  
3. Adicione um caso de erro para quando o total for zero.  
4. Execute novamente todos os testes e verifique se continuam passando.

---

##  Conclusão

Nesta atividade, você:
- Implementou uma calculadora modular em Python.  
- Criou testes unitários automatizados com Pytest.  
- Validou resultados e erros esperados em funções diversas.  
- Entendeu como o pytest ajuda a garantir a qualidade e estabilidade do código.

---

##  Entrega

Envie ao professor:
- O link do respositório GITHUB com a estrutura do projeto de teste.
