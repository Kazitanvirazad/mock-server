from mockserver_app_builder.utils.properties_util import load_properties, set_mockserver_app_build_env
from mockserver_app_builder.utils.dir_util import cleanup_existing_build_dir, get_absolute_path, create_all_build_dir, copyfile
from mockserver_app_builder.utils.cli_util import execute_cli_command


def main():
    properties: dict = load_properties()
    # print(properties)
    set_mockserver_app_build_env(properties=properties)

    cleanup_existing_build_dir()

    maven_path = get_absolute_path("mvn")
    execute_cli_command([maven_path, "clean", "verify", "-Pjar-sign"])

    create_all_build_dir()

    copyfile(source="mockserver-app/target/MockServer.jar", destination="mockserver-app/target/libs/MockServer.jar")


if __name__ == "__main__":
    main()
