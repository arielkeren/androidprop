from adb_shell import AdbShell
from device_property import DeviceProperty


class CycleCountProperty(DeviceProperty):
    def __init__(self, shell: AdbShell):
        self._shell = shell

    def get_raw(self) -> str:
        return self._shell.cat("/sys/class/power_supply/battery/cycle_count")

    def get(self) -> str:
        raw = self.get_raw()

        if raw.lstrip("-").isdigit():
            return f"Battery Cycle Count: {int(raw)}"

        return f"Battery Cycle Count: {raw}"
