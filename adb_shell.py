import subprocess
from types import TracebackType

CAT_END_MARKER = "__END_OF_CAT__"


class AdbShell:
    def __init__(self) -> None:
        self.shell = subprocess.Popen(
            ["adb", "shell"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
        )

    def cat(self, path: str) -> str:
        if self.shell.stdin is None or self.shell.stdout is None:
            raise Exception("Shell process is not properly initialized")

        self.shell.stdin.write(
            f"cat {path} 2>/dev/null || echo N/A; echo {CAT_END_MARKER}\n"
        )
        self.shell.stdin.flush()

        lines: list[str] = []
        while True:
            line = self.shell.stdout.readline()
            if line == "":
                break

            stripped = line.rstrip("\r\n")
            if stripped == CAT_END_MARKER:
                break

            lines.append(stripped)

        if not lines:
            return "N/A"

        return "\n".join(lines).strip()

    def close(self) -> None:
        if self.shell.stdin is not None:
            self.shell.stdin.write("exit\n")
            self.shell.stdin.flush()
        self.shell.wait()

    def __enter__(self) -> "AdbShell":
        return self

    def __exit__(
        self,
        _exc_type: type[BaseException] | None,
        _exc_val: BaseException | None,
        _exc_tb: TracebackType | None,
    ) -> None:
        self.close()
