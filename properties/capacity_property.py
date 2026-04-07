from adb_shell import AdbShell
from device_property import DeviceProperty


class CapacityProperty(DeviceProperty):
    def __init__(self, shell: AdbShell):
        self._shell = shell

    def get_raw(self) -> str:
        return self._shell.cat("/sys/class/power_supply/battery/capacity")

    def get(self) -> str:
        return f"Battery Capacity: {self.get_raw()}%"
