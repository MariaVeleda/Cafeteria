"""Define características comuns das pessoas."""
from abc import ABC, abstractmethod
from numeroinvalido import NumeroTelefoneInvalidoError
from emailnvalido import EmailJaCadastrado
class Cliente(ABC):
    def __init__(self, nome, cpf, telefone, email):
        self.__nome = nome
        self.__cpf = cpf
        self.__telefone = None
        self.telefone = telefone
        self.__email = None
        self.email = email
    @property
    def nome(self):
        return self.__nome
    @property 
    def cpf(self):
        return self.__cpf
    @property
    def telefone(self):
        return self.__telefone
    @property
    def email(self):
        return self.__email
    @telefone.setter
    def telefone(self, novo_telefone):
        if len(novo_telefone) < 9 or len(novo_telefone) > 9:
            raise NumeroTelefoneInvalidoError("O número de telefon deve possuir exatamente 9 algarismos.")
        self.__telefone = novo_telefone
    @email.setter
    def email(self, novo_email):
        if novo_email == self.__email:
            raise EmailJaCadastrado("Esse endereço de e-mail já está cadastrado.")
        self.__email = novo_email
    @abstractmethod
    def definir_dados(self):
        pass
    