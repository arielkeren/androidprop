from adb_shell import AdbShell
from device_property import DeviceProperty


class NetDevTotalsProperty(DeviceProperty):
    def __init__(self, shell: AdbShell):
        self._shell = shell

    def get_raw(self) -> str:
        return self._shell.cat("/proc/net/dev")

    def get(self) -> str:
        raw = self.get_raw()

        total_rx = 0
        total_tx = 0

        for line in raw.split("\n"):
            if ":" not in line:
                continue

            iface, values = line.split(":", 1)
            iface_name = iface.strip()
            if iface_name == "lo":
                continue

            fields = values.split()
            if len(fields) < 9:
                continue

            if fields[0].isdigit():
                total_rx += int(fields[0])
            if fields[8].isdigit():
                total_tx += int(fields[8])

        return f"Network Totals RX/TX: {total_rx:,} / {total_tx:,} bytes"
