from exercicio3 import converter_nota_para_conceito

def test_nota_invalida_acima_de_10():
    # Nota acima de 10 é inválida
    assert converter_nota_para_conceito(10.1) == "Nota inválida"

def test_nota_invalida_abaixo_de_zero():
    # Nota negativa é inválida
    assert converter_nota_para_conceito(-1) == "Nota inválida"

def test_conceito_a():
    # Notas entre 9.0 e 10.0 devem retornar "A"
    assert converter_nota_para_conceito(9.0) == "A"
    assert converter_nota_para_conceito(10.0) == "A"
    assert converter_nota_para_conceito(9.5) == "A"

def test_conceito_b():
    # Notas entre 7.0 e 8.9 devem retornar "B"
    assert converter_nota_para_conceito(7.0) == "B"
    assert converter_nota_para_conceito(8.9) == "B"
    assert converter_nota_para_conceito(8.0) == "B"

def test_conceito_c():
    # Notas entre 5.0 e 6.9 devem retornar "C"
    assert converter_nota_para_conceito(5.0) == "C"
    assert converter_nota_para_conceito(6.9) == "C"

def test_conceito_d():
    # Notas entre 3.0 e 4.9 devem retornar "D"
    assert converter_nota_para_conceito(3.0) == "D"
    assert converter_nota_para_conceito(4.9) == "D"

def test_conceito_f():
    # Notas abaixo de 3.0 devem retornar "F"
    assert converter_nota_para_conceito(2.9) == "F"
    assert converter_nota_para_conceito(0.0) == "F"
