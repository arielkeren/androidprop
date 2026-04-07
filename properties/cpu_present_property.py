from adb_shell import AdbShell
from device_property import DeviceProperty


class CpuPresentProperty(DeviceProperty):
    def __init__(self, shell: AdbShell):
        self._shell = shell

    def get_raw(self) -> str:
        return self._shell.cat("/sys/devices/system/cpu/present")

    def get(self) -> str:
        return f"CPU Present Set: {self.get_raw()}"
