from exercicio4 import calcular_bonus

def test_bonus_avaliacao_bom():
    # Avaliação "Bom" deve gerar 10% de bônus
    assert calcular_bonus(3000.0, "Bom") == 300.0

def test_bonus_avaliacao_excelente():
    # Avaliação "Excelente" deve gerar 20% de bônus
    assert calcular_bonus(3000.0, "Excelente") == 600.0

def test_bonus_avaliacao_regular():
    # Avaliação "Regular" deve gerar 2% de bônus
    assert calcular_bonus(3000.0, "Regular") == 60.0

def test_bonus_avaliacao_ruim_deve_retornar_zero():
    # Avaliação "Ruim" não gera bônus
    assert calcular_bonus(3000.0, "Ruim") == 0.0

def test_bonus_avaliacao_invalida_deve_retornar_zero():
    # Avaliação inválida não gera bônus
    assert calcular_bonus(3000.0, "Mais ou Menos") == 0.0

def test_bonus_salario_negativo_deve_retornar_zero():
    # Salário negativo deve retornar 0.0 independente da avaliação
    assert calcular_bonus(-1000.0, "Excelente") == 0.0
    assert calcular_bonus(-500.0, "Bom") == 0.0
