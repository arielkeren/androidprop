from adb_shell import AdbShell
from device_property import DeviceProperty


class BatteryPresentProperty(DeviceProperty):
    def __init__(self, shell: AdbShell):
        self._shell = shell

    def get_raw(self) -> str:
        return self._shell.cat("/sys/class/power_supply/battery/present")

    def get(self) -> str:
        raw = self.get_raw()

        if raw in {"0", "1"}:
            return f"Battery Present: {'Yes' if raw == '1' else 'No'}"

        return f"Battery Present: {raw}"
