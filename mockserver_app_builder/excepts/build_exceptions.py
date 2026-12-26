class ParseException(Exception):
    """Common base class for all parsing related exceptions."""


class CLIExecutionException(Exception):
    """Common base class for CLI execution related exceptions."""


class PropertiesParseException(ParseException):
    """Failed to parse the properties file"""


class ArgumentParseException(ParseException):
    """Failed to parse the command line arguments"""


class EnvPropertiesException(Exception):
    """Failed to get required property from environment"""


class SystemException(Exception):
    """Failed to execute system operation"""


class SignException(Exception):
    """Failed to sign the application"""


class BuildCopyException(Exception):
    """Failed to copy builed related file"""
