from adb_shell import AdbShell
from device_property import DeviceProperty


class LoadAvgProperty(DeviceProperty):
    def __init__(self, shell: AdbShell):
        self._shell = shell

    def get_raw(self) -> str:
        return self._shell.cat("/proc/loadavg")

    def get(self) -> str:
        raw = self.get_raw()
        parts = raw.split()

        if len(parts) >= 3:
            return f"Load Average (1/5/15m): {parts[0]} {parts[1]} {parts[2]}"

        return f"Load Average: {raw}"
