from adb_shell import AdbShell
from device_property import DeviceProperty


class TimeToEmptyNowProperty(DeviceProperty):
    def __init__(self, shell: AdbShell):
        self._shell = shell

    def get_raw(self) -> str:
        return self._shell.cat("/sys/class/power_supply/battery/time_to_empty_now")

    def get(self) -> str:
        raw = self.get_raw()

        if raw.lstrip("-").isdigit():
            total_seconds = int(raw)
            hours = total_seconds // 3600
            minutes = (total_seconds % 3600) // 60
            return f"Battery Time To Empty: {hours}h {minutes}m"

        return f"Battery Time To Empty: {raw}"
