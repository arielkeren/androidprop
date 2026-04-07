from adb_shell import AdbShell
from device_property import DeviceProperty


class MemAvailableProperty(DeviceProperty):
    def __init__(self, shell: AdbShell):
        self._shell = shell

    def get_raw(self) -> str:
        return self._shell.cat("/proc/meminfo")

    def get(self) -> str:
        raw = self.get_raw()

        for line in raw.split("\n"):
            if line.startswith("MemAvailable:"):
                parts = line.split()
                if len(parts) >= 2 and parts[1].isdigit():
                    available_mib = int(parts[1]) / 1024
                    return f"Memory Available: {available_mib:.0f} MiB"
                return f"Memory Available: {line}"

        return f"Memory Available: {raw}"
