from exercicio5 import aplicar_cupom

def test_cupom10_deve_retornar_10_porcento():
    # CUPOM10 deve funcionar para qualquer valor de compra
    assert aplicar_cupom("CUPOM10", 50.0) == 0.10

def test_cupom10_minusculo_deve_funcionar():
    # O código do cupom não é sensível a maiúsculas/minúsculas
    assert aplicar_cupom("cupom10", 50.0) == 0.10

def test_cupom25_acima_de_100_deve_retornar_25_porcento():
    # CUPOM25 deve funcionar para compras acima de R$ 100,00
    assert aplicar_cupom("CUPOM25", 150.0) == 0.25

def test_cupom25_abaixo_de_100_deve_retornar_zero():
    # CUPOM25 não deve funcionar para compras até R$ 100,00
    assert aplicar_cupom("CUPOM25", 50.0) == 0.0

def test_descontovip_acima_de_500_deve_retornar_35_porcento():
    # DESCONTOVIP deve funcionar para compras acima de R$ 500,00
    assert aplicar_cupom("DESCONTOVIP", 600.0) == 0.35

def test_descontovip_abaixo_de_500_deve_retornar_zero():
    # DESCONTOVIP não deve funcionar para compras até R$ 500,00
    assert aplicar_cupom("DESCONTOVIP", 300.0) == 0.0

def test_cupom_invalido_deve_retornar_zero():
    # Código inválido não gera desconto
    assert aplicar_cupom("CUPOM_FALSO", 200.0) == 0.0
