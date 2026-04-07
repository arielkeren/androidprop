from adb_shell import AdbShell
from device_property import DeviceProperty


class ThermalZone0TempProperty(DeviceProperty):
    def __init__(self, shell: AdbShell):
        self._shell = shell

    def get_raw(self) -> str:
        return self._shell.cat("/sys/class/thermal/thermal_zone0/temp")

    def get(self) -> str:
        raw = self.get_raw()

        if raw.lstrip("-").isdigit():
            return f"Thermal Zone 0 Temp: {int(raw) / 1000:.1f} C"

        return f"Thermal Zone 0 Temp: {raw}"
