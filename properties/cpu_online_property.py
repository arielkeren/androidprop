from adb_shell import AdbShell
from device_property import DeviceProperty


class CpuOnlineProperty(DeviceProperty):
    def __init__(self, shell: AdbShell):
        self._shell = shell

    def get_raw(self) -> str:
        return self._shell.cat("/sys/devices/system/cpu/online")

    def get(self) -> str:
        return f"CPU Online Set: {self.get_raw()}"
