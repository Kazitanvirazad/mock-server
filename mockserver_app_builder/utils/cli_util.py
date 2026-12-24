import platform
import subprocess
from mockserver_app_builder.excepts.build_exceptions import CLIExecutionException, SystemException


def execute_cli_command(args: list):
    try:
        process = subprocess.Popen(
            args,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
        )

        for process_exec_line in process.stdout:
            print(process_exec_line, end="")

        process.wait()
    except KeyboardInterrupt as keyboardinterrupterror:
        raise CLIExecutionException("Keyboard Interruption", keyboardinterrupterror)
    except Exception as error:
        raise CLIExecutionException("Failed Command-Line execution process", error)


def is_windows_os() -> bool:
    os_type = platform.system()
    if os_type is None or os_type.strip() == "":
        raise SystemException("Cannot determine Operating System type")
    if os_type == "Windows":
        return True
    return False
