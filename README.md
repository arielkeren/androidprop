# androidprop

Read battery and system telemetry from an Android device over ADB using a simple Python class-per-property model.

This project opens an interactive `adb shell` session, reads values from Linux/Android sysfs and procfs files (via `cat`), and prints normalized, human-friendly output.

## What This Project Does

- Connects to a device with `adb shell`.
- Reads many battery/power/thermal/network/system values from filesystem-backed kernel interfaces.
- Normalizes common raw units (for example microvolts to volts, tenths of degree to celsius).
- Returns `N/A` for paths that do not exist on a specific device/kernel.

## Why This Approach

Android vendors expose many useful metrics through `/sys` and `/proc`, but availability differs by model/kernel/ROM. This project keeps each metric isolated in its own class, so adding/removing fields is straightforward.

## Project Structure

- `main.py`: entry point; creates shell and prints all configured properties.
- `adb_shell.py`: persistent ADB shell wrapper and robust `cat` reader.
- `device_property.py`: abstract contract for all properties.
- `property_classes.py`: ordered list of property classes to print.
- `property_printer.py`: prints all property values.
- `properties/`: one class per telemetry field.

## Requirements

- Python 3.10+
- Android SDK platform tools (`adb`) available in `PATH`
- A connected Android device with USB debugging enabled

## Run

```bash
py main.py
```

## Property Catalog

The table below documents every currently implemented property class.

| Property Class               | Description                                      | Android File (`cat`)                                    | Example Value            |
| ---------------------------- | ------------------------------------------------ | ------------------------------------------------------- | ------------------------ |
| `AcOnlineProperty`           | Whether AC charger is online                     | `/sys/class/power_supply/ac/online`                     | `Offline`                |
| `BatteryPresentProperty`     | Whether a battery is physically present          | `/sys/class/power_supply/battery/present`               | `Yes`                    |
| `CapacityProperty`           | Battery state of charge percentage               | `/sys/class/power_supply/battery/capacity`              | `100%`                   |
| `CapacityLevelProperty`      | Abstract battery level bucket from kernel driver | `/sys/class/power_supply/battery/capacity_level`        | `Normal`                 |
| `ChargeCounterProperty`      | Estimated charge counter                         | `/sys/class/power_supply/battery/charge_counter`        | `0.010 Ah`               |
| `ChargeFullDesignProperty`   | Battery design full-charge capacity              | `/sys/class/power_supply/battery/charge_full_design`    | `3.200 Ah`               |
| `ChargeFullProperty`         | Learned full-charge capacity                     | `/sys/class/power_supply/battery/charge_full`           | `3.000 Ah`               |
| `ChargeNowProperty`          | Current stored charge                            | `/sys/class/power_supply/battery/charge_now`            | `2.750 Ah`               |
| `Cpu0ScalingCurFreqProperty` | Current frequency of CPU core 0                  | `/sys/devices/system/cpu/cpu0/cpufreq/scaling_cur_freq` | `998 MHz`                |
| `CpuOnlineProperty`          | Online CPU core set/range                        | `/sys/devices/system/cpu/online`                        | `0-7`                    |
| `CpuPresentProperty`         | Present CPU core set/range                       | `/sys/devices/system/cpu/present`                       | `0-7`                    |
| `CurrentAvgProperty`         | Averaged battery current                         | `/sys/class/power_supply/battery/current_avg`           | `0.850 A`                |
| `CurrentNowProperty`         | Instant battery current                          | `/sys/class/power_supply/battery/current_now`           | `0.900 A`                |
| `CycleCountProperty`         | Battery charge cycle count                       | `/sys/class/power_supply/battery/cycle_count`           | `10`                     |
| `HealthProperty`             | Battery health status                            | `/sys/class/power_supply/battery/health`                | `Good`                   |
| `LoadAvgProperty`            | System load average (1/5/15 minutes)             | `/proc/loadavg`                                         | `0.01 0.01 0.00`         |
| `ManufacturerProperty`       | Battery manufacturer string                      | `/sys/class/power_supply/battery/manufacturer`          | `ATL`                    |
| `MemAvailableProperty`       | Available memory from procfs                     | `/proc/meminfo`                                         | `1771 MiB`               |
| `MemTotalProperty`           | Total memory from procfs                         | `/proc/meminfo`                                         | `2976 MiB`               |
| `ModelNameProperty`          | Battery model name                               | `/sys/class/power_supply/battery/model_name`            | `BN5A`                   |
| `NetDevTotalsProperty`       | Aggregated non-loopback RX/TX byte totals        | `/proc/net/dev`                                         | `89,192 / 287,502 bytes` |
| `RmnetRxBytesProperty`       | Cellular interface RX bytes                      | `/sys/class/net/rmnet_data0/statistics/rx_bytes`        | `1,245,831`              |
| `RmnetTxBytesProperty`       | Cellular interface TX bytes                      | `/sys/class/net/rmnet_data0/statistics/tx_bytes`        | `945,200`                |
| `SerialNumberProperty`       | Battery serial number                            | `/sys/class/power_supply/battery/serial_number`         | `ABC12345`               |
| `StatusProperty`             | Battery status (charging/discharging/etc.)       | `/sys/class/power_supply/battery/status`                | `Not charging`           |
| `TechnologyProperty`         | Battery chemistry technology                     | `/sys/class/power_supply/battery/technology`            | `Li-ion`                 |
| `TempProperty`               | Battery temperature (converted to C)             | `/sys/class/power_supply/battery/temp`                  | `25.0 C`                 |
| `ThermalZone0TempProperty`   | Thermal zone 0 temperature (converted to C)      | `/sys/class/thermal/thermal_zone0/temp`                 | `25.0 C`                 |
| `ThermalZone0TypeProperty`   | Thermal zone 0 sensor type                       | `/sys/class/thermal/thermal_zone0/type`                 | `battery`                |
| `TimeToEmptyNowProperty`     | Estimated remaining time to empty                | `/sys/class/power_supply/battery/time_to_empty_now`     | `2h 35m`                 |
| `TimeToFullNowProperty`      | Estimated remaining time to full                 | `/sys/class/power_supply/battery/time_to_full_now`      | `0h 42m`                 |
| `UptimeProperty`             | Device uptime                                    | `/proc/uptime`                                          | `15h 39m`                |
| `UsbOnlineProperty`          | Whether USB power source is online               | `/sys/class/power_supply/usb/online`                    | `Online`                 |
| `UsbTypeProperty`            | USB power/port type                              | `/sys/class/power_supply/usb/type`                      | `USB_PD`                 |
| `VoltageOcvProperty`         | Battery open-circuit voltage                     | `/sys/class/power_supply/battery/voltage_ocv`           | `4.120 V`                |
| `VoltageNowProperty`         | Instant battery voltage                          | `/sys/class/power_supply/battery/voltage_now`           | `5.000 V`                |
| `WlanOperstateProperty`      | Wi-Fi interface operational state                | `/sys/class/net/wlan0/operstate`                        | `up`                     |

## Notes on Units and Availability

- Many battery current/voltage fields are exposed in micro-units (`uA`, `uV`) and converted in code.
- Battery temperature is commonly reported in tenths of a degree Celsius.
- Thermal zone temperatures are commonly reported in millidegrees Celsius.
- Not every path exists on every device. Vendor kernels differ.
- Missing values are intentionally shown as `N/A`.

## Add a New Property

1. Create `properties/<name>_property.py` implementing `DeviceProperty`.
2. Implement `get_raw()` with a single `self._shell.cat(<path>)`.
3. Implement `get()` to format raw output to be readable.
4. Export the class in `properties/__init__.py`.
5. Add it to `PROPERTY_CLASSES` in `property_classes.py`.

## Common Limitations

- Some files require elevated privileges on certain devices/ROMs.
- Interface names vary (`wlan0`, `rmnet_data0`, etc.).
- Values can be stale or unavailable when sensors are asleep.
