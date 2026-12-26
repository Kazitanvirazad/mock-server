from abc import ABC, abstractmethod
from pathlib import Path
from mockserver_app_builder.utils.properties_util import get_env
from mockserver_app_builder.utils.cli_util import is_windows_os, execute_cli_command
from mockserver_app_builder.utils.dir_util import get_exec_absolute_path
from mockserver_app_builder.excepts.build_exceptions import SignException


class AbstractCodeSign(ABC):
    @abstractmethod
    def sign(self):
        pass


class CodeSignWindows(AbstractCodeSign):
    def __init__(self):
        self.signtool_path = get_exec_absolute_path("signtool")
        self.codesign_pfx_path = f"{Path('.').absolute()}{get_env('MOCKSERVER_CODESIGN_PFX')}"
        self.codesign_password = get_env("MOCKSERVER_CODESIGN_PFX_PASSWORD")
        self.codesign_description = get_env("APP_DESCRIPTION")
        self.app_version = get_env("APP_VERSION")
        self.timestamp_url = get_env("TIMESTAMP_URL")

    def sign(self):
        print("[CodeSignWindows] Signing MSI (Authenticode)")
        msi_dir = Path("build").absolute()
        if not msi_dir.is_dir():
            error_message = f"Failed to build. Directory does not exist {msi_dir}"
            print(error_message)
            raise SignException(error_message)
        msi_file = Path(f"build/MockServer-{self.app_version}.msi").absolute()
        if not msi_file.is_file():
            error_message = f"Failed to build. No MockServer-{self.app_version}.msi file found in {msi_dir}."
            print(error_message)
            raise SignException(error_message)

        print(f"[CodeSignWindows] Started Signing: {msi_file}")
        msi_file_path = str(msi_file)

        execute_cli_command(
            [
                self.signtool_path,
                "sign",
                "/v",
                "/fd",
                "SHA256",
                "/td",
                "SHA256",
                "/tr",
                self.timestamp_url,
                "/d",
                self.codesign_description,
                "/f",
                self.codesign_pfx_path,
                "/p",
                self.codesign_password,
                msi_file_path,
            ]
        )
        print(f"[CodeSignWindows] Done Signing: {msi_file}")


class CodeSignMacOs(AbstractCodeSign):
    def sign(self):
        pass


def get_code_signer() -> AbstractCodeSign:
    is_windows = is_windows_os()
    if is_windows:
        return CodeSignWindows()
    else:
        return CodeSignMacOs()
