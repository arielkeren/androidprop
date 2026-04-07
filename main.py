from adb_shell import AdbShell
from property_classes import PROPERTY_CLASSES
from property_printer import PropertyPrinter


def main() -> None:
    with AdbShell() as shell:
        properties = [property_class(shell) for property_class in PROPERTY_CLASSES]
        printer = PropertyPrinter(properties)
        printer.print_all()


if __name__ == "__main__":
    main()
