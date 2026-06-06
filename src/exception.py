class ContaNaoEncontradaError(Exception):
    """Erro lançado quando a conta bancária não existe."""
    pass


class OperacaoInvalidaError(Exception):
    """Erro lançado quando a operação não pode ser realizada (ex.: saldo insuficiente)."""
    pass
