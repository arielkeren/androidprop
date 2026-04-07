from abc import ABC, abstractmethod

from adb_shell import AdbShell


class DeviceProperty(ABC):
    @abstractmethod
    def __init__(self, shell: AdbShell):
        pass

    @abstractmethod
    def get_raw(self) -> str:
        pass

    @abstractmethod
    def get(self) -> str:
        pass
