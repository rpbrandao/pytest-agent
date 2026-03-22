import pytest
from examples.bank_account import ContaBancaria


# ── Fixtures ──────────────────────────────────

@pytest.fixture
def conta():
    return ContaBancaria("João Silva", saldo_inicial=1000.0)


@pytest.fixture
def conta_vazia():
    return ContaBancaria("Maria Souza", saldo_inicial=0.0)


@pytest.fixture
def conta_destino():
    return ContaBancaria("Pedro Lima", saldo_inicial=500.0)


# ── __init__ ──────────────────────────────────

def test_criar_conta_com_saldo_inicial():
    conta = ContaBancaria("Ana", saldo_inicial=500.0)
    assert conta.saldo == 500.0
    assert conta.titular == "Ana"


def test_criar_conta_sem_saldo_inicial():
    conta = ContaBancaria("Bruno")
    assert conta.saldo == 0.0


def test_criar_conta_titular_vazio_levanta_value_error():
    with pytest.raises(ValueError, match="titular"):
        ContaBancaria("")


def test_criar_conta_apenas_espacos_levanta_value_error():
    with pytest.raises(ValueError, match="titular"):
        ContaBancaria("   ")


def test_criar_conta_saldo_negativo_levanta_value_error():
    with pytest.raises(ValueError, match="negativo"):
        ContaBancaria("Carlos", saldo_inicial=-100.0)


def test_titular_com_espacos_nas_bordas_e_normalizado():
    conta = ContaBancaria("  Luisa  ")
    assert conta.titular == "Luisa"


# ── depositar ─────────────────────────────────

def test_depositar_valor_positivo(conta):
    novo_saldo = conta.depositar(200.0)
    assert novo_saldo == pytest.approx(1200.0)
    assert conta.saldo == pytest.approx(1200.0)


def test_depositar_atualiza_historico(conta):
    conta.depositar(100.0)
    assert any("Depósito" in e for e in conta.extrato())


def test_depositar_valor_zero_levanta_value_error(conta):
    with pytest.raises(ValueError, match="positivo"):
        conta.depositar(0)


def test_depositar_valor_negativo_levanta_value_error(conta):
    with pytest.raises(ValueError, match="positivo"):
        conta.depositar(-50.0)


def test_depositar_multiplas_vezes(conta_vazia):
    conta_vazia.depositar(100.0)
    conta_vazia.depositar(200.0)
    assert conta_vazia.saldo == pytest.approx(300.0)


# ── sacar ─────────────────────────────────────

def test_sacar_valor_valido(conta):
    novo_saldo = conta.sacar(300.0)
    assert novo_saldo == pytest.approx(700.0)
    assert conta.saldo == pytest.approx(700.0)


def test_sacar_saldo_inteiro(conta):
    conta.sacar(1000.0)
    assert conta.saldo == pytest.approx(0.0)


def test_sacar_atualiza_historico(conta):
    conta.sacar(100.0)
    assert any("Saque" in e for e in conta.extrato())


def test_sacar_valor_zero_levanta_value_error(conta):
    with pytest.raises(ValueError, match="positivo"):
        conta.sacar(0)


def test_sacar_valor_negativo_levanta_value_error(conta):
    with pytest.raises(ValueError, match="positivo"):
        conta.sacar(-10.0)


def test_sacar_saldo_insuficiente_levanta_value_error(conta_vazia):
    with pytest.raises(ValueError, match="insuficiente"):
        conta_vazia.sacar(100.0)


# ── transferir ────────────────────────────────

def test_transferir_decrementa_origem_e_incrementa_destino(conta, conta_destino):
    conta.transferir(conta_destino, 200.0)
    assert conta.saldo == pytest.approx(800.0)
    assert conta_destino.saldo == pytest.approx(700.0)


def test_transferir_para_si_mesmo_levanta_value_error(conta):
    with pytest.raises(ValueError, match="mesma conta"):
        conta.transferir(conta, 100.0)


def test_transferir_saldo_insuficiente_levanta_value_error(conta_vazia, conta_destino):
    with pytest.raises(ValueError, match="insuficiente"):
        conta_vazia.transferir(conta_destino, 1.0)


def test_transferir_saldo_total(conta, conta_destino):
    conta.transferir(conta_destino, 1000.0)
    assert conta.saldo == pytest.approx(0.0)
    assert conta_destino.saldo == pytest.approx(1500.0)


# ── extrato ───────────────────────────────────

def test_extrato_vazio_inicialmente(conta):
    assert conta.extrato() == []


def test_extrato_registra_deposito(conta):
    conta.depositar(100.0)
    extrato = conta.extrato()
    assert len(extrato) == 1
    assert "100.00" in extrato[0]


def test_extrato_registra_multiplas_operacoes(conta, conta_destino):
    conta.depositar(500.0)
    conta.sacar(200.0)
    conta.transferir(conta_destino, 100.0)
    assert len(conta.extrato()) == 3


def test_extrato_retorna_copia_nao_referencia(conta):
    conta.depositar(100.0)
    ext = conta.extrato()
    ext.append("item falso")
    assert len(conta.extrato()) == 1  # original não foi modificado
