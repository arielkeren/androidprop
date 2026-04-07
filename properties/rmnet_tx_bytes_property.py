from adb_shell import AdbShell
from device_property import DeviceProperty


class RmnetTxBytesProperty(DeviceProperty):
    def __init__(self, shell: AdbShell):
        self._shell = shell

    def get_raw(self) -> str:
        return self._shell.cat("/sys/class/net/rmnet_data0/statistics/tx_bytes")

    def get(self) -> str:
        raw = self.get_raw()

        if raw.isdigit():
            return f"Cellular TX Bytes: {int(raw):,}"

        return f"Cellular TX Bytes: {raw}"
