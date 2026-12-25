from mockserver_app_builder.utils.properties_util import get_env, load_properties, set_mockserver_app_build_env
from mockserver_app_builder.utils.dir_util import cleanup_existing_build_dir, get_absolute_path, create_all_build_dir, copy_build_file
from mockserver_app_builder.utils.cli_util import execute_cli_command
from mockserver_app_builder.utils.jpackage import get_jpackage_executor


def main():
    properties: dict = load_properties()
    set_mockserver_app_build_env(properties=properties)

    cleanup_existing_build_dir()

    maven_path = get_absolute_path("mvn")
    execute_cli_command([maven_path, "clean", "verify", "-Pjar-sign"])

    create_all_build_dir()

    copy_build_file(source="mockserver-app/target/MockServer.jar", destination="mockserver-app/target/libs/MockServer.jar")

    jpackage_executor = get_jpackage_executor()
    jpackage_executor.execute()

    app_version = get_env("APP_VERSION")
    copy_build_file(source=f"mockserver-app/target/installer/MockServer-{app_version}.msi", destination="build/")


if __name__ == "__main__":
    main()
