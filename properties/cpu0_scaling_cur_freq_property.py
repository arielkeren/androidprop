from adb_shell import AdbShell
from device_property import DeviceProperty


class Cpu0ScalingCurFreqProperty(DeviceProperty):
    def __init__(self, shell: AdbShell):
        self._shell = shell

    def get_raw(self) -> str:
        return self._shell.cat("/sys/devices/system/cpu/cpu0/cpufreq/scaling_cur_freq")

    def get(self) -> str:
        raw = self.get_raw()

        if raw.lstrip("-").isdigit():
            return f"CPU0 Current Frequency: {int(raw) / 1000:.0f} MHz"

        return f"CPU0 Current Frequency: {raw}"
