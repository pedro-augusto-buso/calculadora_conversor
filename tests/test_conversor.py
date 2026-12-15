import pytest

from conversor import (
    celsius_para_fahrenheit,
    fahrenheit_para_celsius,
    kg_para_libras,
    km_para_milhas,
    libras_para_kg,
    milhas_para_km,
)


def test_km_para_milhas():
    assert km_para_milhas(1.609344) == pytest.approx(1)
    assert km_para_milhas(0) == 0


def test_milhas_para_km():
    assert milhas_para_km(1) == pytest.approx(1.609344)


def test_celsius_para_fahrenheit():
    assert celsius_para_fahrenheit(0) == pytest.approx(32)
    assert celsius_para_fahrenheit(100) == pytest.approx(212)
    assert celsius_para_fahrenheit(-40) == pytest.approx(-40)


def test_fahrenheit_para_celsius():
    assert fahrenheit_para_celsius(32) == pytest.approx(0)
    assert fahrenheit_para_celsius(212) == pytest.approx(100)


def test_kg_para_libras():
    assert kg_para_libras(0.45359237) == pytest.approx(1)


def test_libras_para_kg():
    assert libras_para_kg(1) == pytest.approx(0.45359237)


@pytest.mark.parametrize("valor", [0, 1, 37.5, -10, 1000])
def test_ida_e_volta(valor):
    assert milhas_para_km(km_para_milhas(valor)) == pytest.approx(valor)
    assert fahrenheit_para_celsius(celsius_para_fahrenheit(valor)) == pytest.approx(valor)
    assert libras_para_kg(kg_para_libras(valor)) == pytest.approx(valor)
