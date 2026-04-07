from adb_shell import AdbShell
from device_property import DeviceProperty


class UptimeProperty(DeviceProperty):
    def __init__(self, shell: AdbShell):
        self._shell = shell

    def get_raw(self) -> str:
        return self._shell.cat("/proc/uptime")

    def get(self) -> str:
        raw = self.get_raw()
        parts = raw.split()

        if parts and parts[0].replace(".", "", 1).isdigit():
            total_seconds = int(float(parts[0]))
            hours = total_seconds // 3600
            minutes = (total_seconds % 3600) // 60
            return f"System Uptime: {hours}h {minutes}m"

        return f"System Uptime: {raw}"
