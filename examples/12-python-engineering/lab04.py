from abc import ABC, abstractmethod
class Search(ABC):
    @abstractmethod
    def find(self,q: str) -> list[str]: ...
class Local(Search):
    def find(self,q: str) -> list[str]: return [q]
print(Local().find("book"))
