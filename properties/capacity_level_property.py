from adb_shell import AdbShell
from device_property import DeviceProperty


class CapacityLevelProperty(DeviceProperty):
    def __init__(self, shell: AdbShell):
        self._shell = shell

    def get_raw(self) -> str:
        return self._shell.cat("/sys/class/power_supply/battery/capacity_level")

    def get(self) -> str:
        return f"Battery Capacity Level: {self.get_raw()}"
