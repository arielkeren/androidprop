from adb_shell import AdbShell
from device_property import DeviceProperty


class RmnetRxBytesProperty(DeviceProperty):
    def __init__(self, shell: AdbShell):
        self._shell = shell

    def get_raw(self) -> str:
        return self._shell.cat("/sys/class/net/rmnet_data0/statistics/rx_bytes")

    def get(self) -> str:
        raw = self.get_raw()

        if raw.isdigit():
            return f"Cellular RX Bytes: {int(raw):,}"

        return f"Cellular RX Bytes: {raw}"
