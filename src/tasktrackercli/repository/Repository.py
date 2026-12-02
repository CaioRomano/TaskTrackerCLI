from abc import ABC, abstractmethod


class Repository(ABC):
    @abstractmethod
    def setup(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def _create_json_file(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def get_by_status(self, status: str):
        raise NotImplementedError

    @abstractmethod
    def _get_task_index_by_id(self, id_task: int):
        raise NotImplementedError

    @abstractmethod
    def get_all(self):
        raise NotImplementedError

    @abstractmethod
    def add(self, description: str) -> None:
        raise NotImplementedError

    @abstractmethod
    def update(self, id_task: int, description: str) -> None:
        raise NotImplementedError

    @abstractmethod
    def delete(self, id_task: int) -> None:
        raise NotImplementedError