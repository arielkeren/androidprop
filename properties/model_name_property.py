from adb_shell import AdbShell
from device_property import DeviceProperty


class ModelNameProperty(DeviceProperty):
    def __init__(self, shell: AdbShell):
        self._shell = shell

    def get_raw(self) -> str:
        return self._shell.cat("/sys/class/power_supply/battery/model_name")

    def get(self) -> str:
        return f"Battery Model Name: {self.get_raw()}"
