import shutil
from pathlib import Path
from mockserver_app_builder.excepts.build_exceptions import CLIExecutionException, BuildCopyException


def cleanup_existing_build_dir():
    for raw_path in ["./mockserver-app/target", "./mockserver-core/target", "./build"]:
        path = Path(raw_path)
        if path.is_dir():
            shutil.rmtree(path)


def get_exec_absolute_path(command: str) -> str:
    path = shutil.which(command)
    if path is None:
        raise CLIExecutionException("maven installation path not found. Install maven to continue.")
    return path


def create_all_build_dir():
    lib_path = Path("mockserver-app/target/libs")
    installer_path = Path("mockserver-app/target/installer")
    installer_work_path = Path("mockserver-app/target/installer-work")
    build_path = Path("build")

    if not lib_path.is_dir():
        lib_path.mkdir(mode=0o777)
    if not installer_path.is_dir():
        installer_path.mkdir(mode=0o777)
    if not installer_work_path.is_dir():
        installer_work_path.mkdir(mode=0o777)
    if not build_path.is_dir():
        build_path.mkdir(mode=0o777)


def copy_build_file(source: str, destination: str):
    try:
        shutil.copy2(dst=destination, src=source)
    except Exception as error:
        raise BuildCopyException(f"Failed to copy {source}", error)
