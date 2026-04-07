from adb_shell import AdbShell
from device_property import DeviceProperty


class VoltageOcvProperty(DeviceProperty):
    def __init__(self, shell: AdbShell):
        self._shell = shell

    def get_raw(self) -> str:
        return self._shell.cat("/sys/class/power_supply/battery/voltage_ocv")

    def get(self) -> str:
        raw = self.get_raw()

        if raw.lstrip("-").isdigit():
            return f"Battery OCV Voltage: {int(raw) / 1_000_000:.3f} V"

        return f"Battery OCV Voltage: {raw}"
