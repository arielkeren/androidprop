from adb_shell import AdbShell
from device_property import DeviceProperty


class UsbOnlineProperty(DeviceProperty):
    def __init__(self, shell: AdbShell):
        self._shell = shell

    def get_raw(self) -> str:
        return self._shell.cat("/sys/class/power_supply/usb/online")

    def get(self) -> str:
        raw = self.get_raw()

        if raw in {"0", "1"}:
            status = "Online" if raw == "1" else "Offline"
            return f"USB Power: {status}"

        return f"USB Power: {raw}"
