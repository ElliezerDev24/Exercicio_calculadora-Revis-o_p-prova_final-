import math

class Calculadora:
    #Função para verificar se os valores inseridos pelo usuário são numéricos 
    def _verificar_numeros(self, *valores):
        if not all(isinstance(v, (int, float)) for v in valores):
            raise TypeError("Os valores devem ser numéricos.")

    def soma(self, a, b):
        self._verificar_numeros(a, b)
        return a + b

    def subtracao(self, a, b):
        self._verificar_numeros(a, b)
        return a - b

    def multiplicacao(self, a, b):
        self._verificar_numeros(a, b)
        return a * b

    def divisao(self, a, b):
        self._verificar_numeros(a, b)
        if b == 0:
            raise ValueError("Divisão por zero não é permitida.")
        return a / b

    def potenciacao(self, a, b):
        self._verificar_numeros(a, b)
        return a ** b

    def raiz_quadrada(self, a):
        self._verificar_numeros(a)
        if a < 0:
            raise ValueError("Não é possível calcular a raiz quadrada de um número negativo.")
        return math.sqrt(a)
        #O sqrt integrado com o math gera uma função completa para calcular a raíz quadrada
        #O math fornece acesso a funções e constantes matemáticas, recomendado para operações mais complexas

    def media(self, numeros):
        if not isinstance(numeros, list):
            raise TypeError("A entrada deve ser uma lista de números.")
        if not numeros:
            raise ValueError("A lista de números não pode estar vazia.")
        if not all(isinstance(n, (int, float)) for n in numeros):
            raise TypeError("Todos os elementos da lista devem ser numéricos.")
        return sum(numeros) / len(numeros)

    def modulo(self, a):
        self._verificar_numeros(a)
        return abs(a)

    def percentual(self, parte, total):
        self._verificar_numeros(parte, total)
        if total == 0:
            raise ValueError("O total não pode ser zero ao calcular o percentual.")
        return (parte / total) * 100

    

