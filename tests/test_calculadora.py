import pytest

from calculadora import dividir, multiplicar, potencia, somar, subtrair


def test_somar():
    assert somar(2, 3) == 5
    assert somar(-1, 1) == 0
    assert somar(0.1, 0.2) == pytest.approx(0.3)


def test_subtrair():
    assert subtrair(10, 4) == 6
    assert subtrair(0, 5) == -5


def test_multiplicar():
    assert multiplicar(3, 4) == 12
    assert multiplicar(-2, 5) == -10
    assert multiplicar(7, 0) == 0


def test_dividir():
    assert dividir(10, 2) == 5
    assert dividir(1, 4) == 0.25


def test_dividir_por_zero():
    with pytest.raises(ZeroDivisionError):
        dividir(5, 0)


def test_potencia():
    assert potencia(2, 3) == 8
    assert potencia(5, 0) == 1
    assert potencia(9, 0.5) == pytest.approx(3)
