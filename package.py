from mockserver_app_builder.utils.properties_util import get_env, load_properties, set_mockserver_app_build_env
from mockserver_app_builder.utils.dir_util import cleanup_existing_build_dir, get_exec_absolute_path, create_all_build_dir, copy_build_file
from mockserver_app_builder.utils.cli_util import execute_cli_command
from mockserver_app_builder.utils.jpackage import get_jpackage_executor
from mockserver_app_builder.utils.codesign import get_code_signer


def main():
    print("Loading signing properties")
    properties: dict = load_properties()
    set_mockserver_app_build_env(properties=properties)

    print("Packaging Started")

    print("Deleting existing build directory")
    cleanup_existing_build_dir()

    print("Building Maven project")
    maven_path = get_exec_absolute_path("mvn")
    execute_cli_command([maven_path, "clean", "verify", "-Pjar-sign"])

    print("Creating required build directories")
    create_all_build_dir()

    print("Copying jar")
    copy_build_file(source="mockserver-app/target/MockServer.jar", destination="mockserver-app/target/libs/MockServer.jar")

    jpackage_executor = get_jpackage_executor()
    jpackage_executor.execute()

    print("Copying msi installer to build directory!")
    app_version = get_env("APP_VERSION")
    copy_build_file(source=f"mockserver-app/target/installer/MockServer-{app_version}.msi", destination="build/")

    code_signer = get_code_signer()
    code_signer.sign()


if __name__ == "__main__":
    print("MockServer Packaging")
    main()
