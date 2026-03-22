"""
examples/bank_account.py
BankAccount class — demonstrates agent test generation for classes.
"""


class ContaBancaria:
    """Simple bank account with deposit, withdrawal, and transfer operations."""

    def __init__(self, titular: str, saldo_inicial: float = 0.0):
        if not titular or not titular.strip():
            raise ValueError("O titular não pode ser vazio")
        if saldo_inicial < 0:
            raise ValueError("Saldo inicial não pode ser negativo")
        self.titular = titular.strip()
        self._saldo = saldo_inicial
        self._historico: list[str] = []

    @property
    def saldo(self) -> float:
        return self._saldo

    def depositar(self, valor: float) -> float:
        """
        Deposit a positive amount.

        Returns:
            New balance after deposit.

        Raises:
            ValueError: If valor <= 0.
        """
        if valor <= 0:
            raise ValueError("O valor do depósito deve ser positivo")
        self._saldo += valor
        self._historico.append(f"Depósito: +R${valor:.2f}")
        return self._saldo

    def sacar(self, valor: float) -> float:
        """
        Withdraw a positive amount.

        Returns:
            New balance after withdrawal.

        Raises:
            ValueError: If valor <= 0 or insufficient funds.
        """
        if valor <= 0:
            raise ValueError("O valor do saque deve ser positivo")
        if valor > self._saldo:
            raise ValueError(f"Saldo insuficiente. Saldo atual: R${self._saldo:.2f}")
        self._saldo -= valor
        self._historico.append(f"Saque: -R${valor:.2f}")
        return self._saldo

    def transferir(self, destino: "ContaBancaria", valor: float) -> None:
        """
        Transfer valor from this account to destino.

        Raises:
            ValueError: If valor <= 0, insufficient funds, or same account.
        """
        if destino is self:
            raise ValueError("Não é possível transferir para a mesma conta")
        self.sacar(valor)
        destino.depositar(valor)

    def extrato(self) -> list[str]:
        """Return a copy of the transaction history."""
        return list(self._historico)
