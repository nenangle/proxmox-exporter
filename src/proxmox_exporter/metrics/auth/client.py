from abc import ABC, abstractmethod

class AuthClient(ABC):
    @abstractmethod
    def get_auth_header() -> str:
        pass

class APITokenAuthClient(AuthClient):
    def get_auth_header():
        pass