from abc import ABC, abstractmethod


class Paiement(ABC):
    def __init__(self, montant: float):
        if montant <= 0:
            raise ValueError("Montant invalide")
        self._montant = montant

    @abstractmethod
    def payer(self) -> str:
        pass


class CarteBancaire(Paiement):
    def __init__(self, montant: float, numero: str, cvv: str):
        super().__init__(montant)
        if not numero.isdigit():
            raise ValueError("Numéro invalide")
        if not (cvv.isdigit() and len(cvv) == 3):
            raise ValueError("CVV invalide")

        self.numero = numero
        self.cvv = cvv

    def payer(self) -> str:
        return f"Carte bancaire : paiement de {self._montant:.2f} € effectué"


class PayPal(Paiement):
    def __init__(self, montant: float, email: str, token: str):
        super().__init__(montant)
        if "@" not in email:
            raise ValueError("Email invalide")
        if not token:
            raise ValueError("Token invalide")

        self.email = email
        self.token = token

    def payer(self) -> str:
        return f"PayPal : paiement de {self._montant:.2f} € effectué"


class Crypto(Paiement):
    def __init__(self, montant: float, wallet_id: str, reseau: str):
        super().__init__(montant)
        if not wallet_id:
            raise ValueError("Wallet invalide")
        if not reseau:
            raise ValueError("Réseau invalide")

        self.wallet_id = wallet_id
        self.reseau = reseau

    def payer(self) -> str:
        return f"Crypto ({self.reseau}) : paiement de {self._montant:.2f} € effectué"


def traiter_paiements(liste):
    for paiement in liste:
        print(paiement.payer())


if __name__ == "__main__":
    paiements = [
        CarteBancaire(100, "1234567812345678", "123"),
        CarteBancaire(50, "8765432187654321", "456"),
        PayPal(30, "a@mail.com", "tok1"),
        PayPal(75, "b@mail.com", "tok2"),
        Crypto(200, "wallet1", "BTC"),
        Crypto(150, "wallet2", "ETH"),
    ]

    traiter_paiements(paiements)
