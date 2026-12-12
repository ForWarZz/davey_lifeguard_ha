"""Constants for the Davey Lifeguard Home Assistant integration."""

from homeassistant.const import Platform

DOMAIN = "davey_lifeguard"
DEFAULT_NAME = "Davey Lifeguard"
BASE_URL = "https://lg.dwprod.co"

TIMESTAMP_INTERVAL = 10  # seconds

DEFAULT_SCAN_INTERVAL = 300  # seconds

PLATFORMS: list[Platform] = [
    Platform.BINARY_SENSOR,
    Platform.SELECT,
    Platform.SENSOR,
    Platform.SWITCH,
]

# Auth
CONF_TOKEN = "lifeguard_account_token"
CONF_REFRESH_TOKEN = "lifeguard_refresh_token"
CONF_USER_ID = "lifeguard_user_id"

# Device secrets returned by the API, never written to the logs
SENSITIVE_KEYS = {"token", "certArn", "certData"}

# also redacted from the diagnostics download
DIAGNOSTICS_REDACT = SENSITIVE_KEYS | {
    "refreshToken",
    "serialNumber",
    "email",
    "userId",
    "id",
    "ssid",
    "macAddress",
    "ipAddress",
}

DAVEY_STATUS_SENSOR_KEY = "isConnected"

# Sensors
PH_SENSOR_KEY = "ph"
TEMP_SENSOR_KEY = "temp"
SALT_SENSOR_KEY = "salinity"
ORP_SENSOR_KEY = "orp"
VSD_PUMP_SPEED_KEY = "vsdPumpSpeed"

CELL_OUTPUT_KEY = "cellOutput"

# Targets
TEMP_TARGET_KEY = "tempTarget"
PH_TARGET_KEY = "phTarget"
ORP_TARGET_KEY = "orpTarget"

VSD_TARGET_SPEED_KEY = "vsdPumpSpeed"

# keys under which the account data may carry the salinity
# target. None of them is documented; a write is refused when none is present.
SALINITY_TARGET_KEYS = ("salinityTarget", "saltTarget", "salinity_target")

# Binary status sensors
PH_BIN_STATUS_KEY = "phConnected"
TEMP_BIN_STATUS_KEY = "tempConnected"
SALT_BIN_STATUS_KEY = "salinityConnected"
ORP_BIN_STATUS_KEY = "orpConnected"
FLOW_BIN_STATUS_KEY = "flow"

# Error status sensors
FLOW_ERROR_KEY = "flowError"
PH_ERROR_KEY = "phError"
SALT_ERROR_KEY = "saltError"
ORP_ERROR_KEY = "orpError"

VSD_BIN_STATUS_KEY = "isVsdPumpConnected"

MANUAL_OPTION_KEY = "MANUAL"
BOOT_OPTION_KEY = "BOOST"
