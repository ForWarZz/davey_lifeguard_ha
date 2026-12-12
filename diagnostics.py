"""Diagnostics for Davey Lifeguard: data with secrets redacted."""

from typing import Any

from homeassistant.components.diagnostics import async_redact_data
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant

from .const import CONF_REFRESH_TOKEN, CONF_TOKEN, CONF_USER_ID, DIAGNOSTICS_REDACT, DOMAIN


async def async_get_config_entry_diagnostics(
    hass: HomeAssistant, entry: ConfigEntry
) -> dict[str, Any]:
    """Return the last data read from the cloud, without secrets."""
    coordinator = hass.data[DOMAIN][entry.entry_id]
    return {
        "entry": async_redact_data(
            dict(entry.data), {CONF_TOKEN, CONF_REFRESH_TOKEN, CONF_USER_ID, "email"}
        ),
        "data": async_redact_data(coordinator.data or {}, DIAGNOSTICS_REDACT),
    }
