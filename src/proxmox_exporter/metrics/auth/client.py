from abc import ABC, abstractmethod

from proxmox_exporter import USERNAME, PASSWORD, TOKEN, TOKEN_NAME, AUTH_MECHANISM

class AuthClient(ABC):
    @abstractmethod
    def get_auth_header(self) -> str:
        pass

class BasicAuthClient(AuthClient):
    def get_auth_header(self):
        pass

class APITokenAuthClient(AuthClient):
    def get_auth_header(self):
        return f"PVEAPIToken={USERNAME}!{TOKEN_NAME}={TOKEN}"