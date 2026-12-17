from abc import ABC, abstractmethod


class User(ABC):
    def __init__(self, name: str, user_id: str):
        self.name = name
        self.user_id = user_id

    @abstractmethod
    def get_role_permissions(self) -> list[str]:
        pass
