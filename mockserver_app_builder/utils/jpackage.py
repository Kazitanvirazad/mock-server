from mockserver_app_builder.utils.properties_util import get_env
from mockserver_app_builder.utils.cli_util import is_windows_os, execute_cli_command
from abc import ABC, abstractmethod


class JPackageExecutor(ABC):
    @abstractmethod
    def execute(self):
        pass


class WindowsJPackageExecutor(JPackageExecutor):
    def __init__(self):
        self.app_version = get_env("APP_VERSION")
        self.java_home = get_env("JAVA_HOME")
        self.javafx_runtime = get_env("JAVAFX_JRE")
        self.author_name = get_env("AUTHOR_NAME")

    def execute(self):
        print("[WindowsJPackageExecutor] Packaging Windows MSI")
        execute_cli_command(
            [
                f"{self.java_home}\\bin\\jpackage",
                "--name",
                "MockServer",
                "--vendor",
                self.author_name,
                "--verbose",
                "--app-version",
                self.app_version,
                "--main-jar",
                "MockServer.jar",
                "--main-class",
                "com.server.app.Launcher",
                "--icon",
                "mockserver-app/appicon.ico",
                "--input",
                "mockserver-app/target/libs",
                "--temp",
                "mockserver-app/target/installer-work",
                "--dest",
                "mockserver-app/target/installer",
                "--type",
                "msi",
                "--win-menu",
                "--win-shortcut",
                "--win-per-user-install",
                "--win-dir-chooser",
                "--win-shortcut-prompt",
                "--win-menu-group",
                "MockServer",
                "--runtime-image",
                self.javafx_runtime,
            ]
        )
        print("[WindowsJPackageExecutor] Packaging script execution complete!")


class MacOSJPackageExecutor(JPackageExecutor):
    def __init__(self):
        self.app_version = get_env("APP_VERSION")
        self.java_home = get_env("JAVA_HOME")
        self.javafx_runtime = get_env("JAVAFX_JRE")
        self.author_name = get_env("AUTHOR_NAME")

    def execute(self):
        print("[MacOSJPackageExecutor] Packaging MacOS DMG for ARM only")
        execute_cli_command(
            [
                f"{self.java_home}/bin/jpackage",
                "--name",
                "MockServer",
                "--vendor",
                self.author_name,
                "--verbose",
                "--app-version",
                self.app_version,
                "--main-jar",
                "MockServer.jar",
                "--main-class",
                "com.server.app.Launcher",
                "--icon",
                "mockserver-app/appicon.icns",
                "--input",
                "mockserver-app/target/libs",
                "--temp",
                "mockserver-app/target/installer-work",
                "--dest",
                "mockserver-app/target/installer",
                "--type",
                "dmg",
                "--mac-package-identifier",
                "MockServer",
                "--mac-package-name",
                "MockServer",
                "--runtime-image",
                self.javafx_runtime,
            ]
        )
        print("[MacOSJPackageExecutor] Packaging script execution complete!")


def get_jpackage_executor() -> JPackageExecutor:
    is_windows = is_windows_os()
    if is_windows:
        return WindowsJPackageExecutor()
    else:
        return MacOSJPackageExecutor()
