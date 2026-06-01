from abc import ABC, abstractmethod


class BaseTool(ABC):
    name: str

    @abstractmethod
    def run(self, content: str) -> str:
        pass
