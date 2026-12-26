import os
import argparse
from mockserver_app_builder.excepts.build_exceptions import PropertiesParseException, ArgumentParseException, EnvPropertiesException
from mockserver_app_builder.utils.cli_util import is_windows_os


def load_cli_arguments(properties: dict):
    parser = argparse.ArgumentParser(description="MockServer app secrets argument parser")
    parser.add_argument("-jssp", "--jarsign_storepass", type=str, default=None, help="Jar Sign Store Password")
    parser.add_argument("-cspp", "--codesign_pfx_password", type=str, default=None, help="Code Sign PFX Password")
    args = parser.parse_args()
    if not is_valid_cli_arg(args.jarsign_storepass) or not is_valid_cli_arg(args.codesign_pfx_password):
        raise ArgumentParseException(
            "Failed to parse mandatory command line arguments",
            "codesign_pfx_password and jarsign_storepass are required",
        )
    else:
        properties.update(
            {
                "MOCKSERVER_JARSIGN_STOREPASS": str(args.jarsign_storepass).strip(),
                "MOCKSERVER_CODESIGN_PFX_PASSWORD": str(args.codesign_pfx_password).strip(),
            }
        )


def load_os_specific_properties(properties: dict):
    is_windows = is_windows_os()
    keystore = properties.get("MOCKSERVER_JARSIGN_KEYSTORE_WIN") if is_windows else properties.get("MOCKSERVER_JARSIGN_KEYSTORE_MAC")
    codesign = properties.get("MOCKSERVER_CODESIGN_PFX_WIN") if is_windows else properties.get("MOCKSERVER_CODESIGN_PFX_MAC")
    properties.update(
        {
            "MOCKSERVER_JARSIGN_KEYSTORE": str(keystore).strip(),
            "MOCKSERVER_CODESIGN_PFX": str(codesign).strip(),
        }
    )


def is_valid_cli_arg(raw_argument: str) -> bool:
    if not raw_argument:
        return False
    argument = raw_argument.strip()
    if len(argument) < 1:
        return False
    return True


def load_properties() -> dict:
    props = dict()
    try:
        with open("mockserver_app_builder/signtools/signing.properties", "r", encoding="utf-8") as props_file:
            raw_props = props_file.readlines()
            props = {raw_prop.split("=")[0].strip(): raw_prop.split("=")[1].strip() for raw_prop in raw_props if raw_prop and not raw_prop.strip().startswith("#") and len(raw_prop.split("=")) == 2}
    except Exception as error:
        raise PropertiesParseException("Failed to parse signing.properties file", error)
    # loading command line arguments
    load_cli_arguments(properties=props)
    # loading operating system specific properties
    load_os_specific_properties(properties=props)
    return props


def set_mockserver_app_build_env(properties: dict):
    for key, value in properties.items():
        os.environ[key] = value


def get_env(variable_name: str) -> str:
    result = os.environ.get(key=variable_name, default=None)
    if result is None:
        raise EnvPropertiesException(f"Failed to get '{variable_name}' from environment")
    return result
