from adb_shell import AdbShell
from device_property import DeviceProperty


class TempProperty(DeviceProperty):
    def __init__(self, shell: AdbShell):
        self._shell = shell

    def get_raw(self) -> str:
        return self._shell.cat("/sys/class/power_supply/battery/temp")

    def get(self) -> str:
        raw = self.get_raw()

        # Most Android kernels expose temperature in tenths of a degree C.
        if raw.lstrip("-").isdigit():
            return f"Battery Temperature: {int(raw) / 10:.1f} C"

        return f"Battery Temperature: {raw}"
