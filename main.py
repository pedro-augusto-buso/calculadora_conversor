"""Menu no terminal da calculadora e conversor."""

import calculadora
import conversor


def ler_numero(mensagem: str) -> float:
    """Pede um número até o usuário digitar um valor válido."""
    while True:
        texto = input(mensagem).replace(",", ".")
        try:
            return float(texto)
        except ValueError:
            print("Valor inválido, tente de novo.")


OPERACOES = {
    "1": ("Somar", calculadora.somar),
    "2": ("Subtrair", calculadora.subtrair),
    "3": ("Multiplicar", calculadora.multiplicar),
    "4": ("Dividir", calculadora.dividir),
    "5": ("Potência", calculadora.potencia),
}

CONVERSOES = {
    "1": ("km -> milhas", conversor.km_para_milhas),
    "2": ("milhas -> km", conversor.milhas_para_km),
    "3": ("Celsius -> Fahrenheit", conversor.celsius_para_fahrenheit),
    "4": ("Fahrenheit -> Celsius", conversor.fahrenheit_para_celsius),
    "5": ("kg -> libras", conversor.kg_para_libras),
    "6": ("libras -> kg", conversor.libras_para_kg),
}


def menu_calculadora() -> None:
    for chave, (nome, _) in OPERACOES.items():
        print(f"  {chave}. {nome}")
    escolha = input("Escolha: ")
    if escolha not in OPERACOES:
        print("Opção inválida.")
        return
    nome, funcao = OPERACOES[escolha]
    a = ler_numero("Primeiro número: ")
    b = ler_numero("Segundo número: ")
    try:
        print(f"Resultado: {funcao(a, b)}")
    except ZeroDivisionError as erro:
        print(f"Erro: {erro}")


def menu_conversor() -> None:
    for chave, (nome, _) in CONVERSOES.items():
        print(f"  {chave}. {nome}")
    escolha = input("Escolha: ")
    if escolha not in CONVERSOES:
        print("Opção inválida.")
        return
    nome, funcao = CONVERSOES[escolha]
    valor = ler_numero("Valor: ")
    print(f"Resultado: {funcao(valor):.2f}")


def main() -> None:
    while True:
        print("\n=== Calculadora e Conversor ===")
        print("1. Calculadora")
        print("2. Conversor de unidades")
        print("0. Sair")
        opcao = input("Escolha: ")
        if opcao == "1":
            menu_calculadora()
        elif opcao == "2":
            menu_conversor()
        elif opcao == "0":
            print("Até mais!")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
