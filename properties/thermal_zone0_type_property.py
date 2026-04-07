from adb_shell import AdbShell
from device_property import DeviceProperty


class ThermalZone0TypeProperty(DeviceProperty):
    def __init__(self, shell: AdbShell):
        self._shell = shell

    def get_raw(self) -> str:
        return self._shell.cat("/sys/class/thermal/thermal_zone0/type")

    def get(self) -> str:
        return f"Thermal Zone 0 Type: {self.get_raw()}"
