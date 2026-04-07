from device_property import DeviceProperty


class PropertyPrinter:
    def __init__(self, properties: list[DeviceProperty]):
        self._properties = properties

    def print_all(self):
        for prop in self._properties:
            print(prop.get())
