from adb_shell import AdbShell
from device_property import DeviceProperty


class MemTotalProperty(DeviceProperty):
    def __init__(self, shell: AdbShell):
        self._shell = shell

    def get_raw(self) -> str:
        return self._shell.cat("/proc/meminfo")

    def get(self) -> str:
        raw = self.get_raw()

        for line in raw.split("\n"):
            if line.startswith("MemTotal:"):
                parts = line.split()
                if len(parts) >= 2 and parts[1].isdigit():
                    total_mib = int(parts[1]) / 1024
                    return f"Memory Total: {total_mib:.0f} MiB"
                return f"Memory Total: {line}"

        return f"Memory Total: {raw}"
