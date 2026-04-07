from adb_shell import AdbShell
from device_property import DeviceProperty


class WlanOperstateProperty(DeviceProperty):
    def __init__(self, shell: AdbShell):
        self._shell = shell

    def get_raw(self) -> str:
        return self._shell.cat("/sys/class/net/wlan0/operstate")

    def get(self) -> str:
        return f"WLAN State: {self.get_raw()}"
