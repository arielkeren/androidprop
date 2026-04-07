from adb_shell import AdbShell
from device_property import DeviceProperty


class CurrentNowProperty(DeviceProperty):
    def __init__(self, shell: AdbShell):
        self._shell = shell

    def get_raw(self) -> str:
        return self._shell.cat("/sys/class/power_supply/battery/current_now")

    def get(self) -> str:
        raw = self.get_raw()

        if raw.lstrip("-").isdigit():
            return f"Battery Current: {int(raw) / 1_000_000:.3f} A"

        return f"Battery Current: {raw}"
