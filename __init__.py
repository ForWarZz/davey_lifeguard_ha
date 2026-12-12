"""Initialize the Davey Lifeguard integration."""

import logging

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import ConfigEntryAuthFailed, ConfigEntryNotReady

from .const import CONF_REFRESH_TOKEN, CONF_TOKEN, CONF_USER_ID, DOMAIN, PLATFORMS
from .coordinator import DaveyCoordinator
from .davey.api import DaveyAPI
from .davey.davey_exception import DaveyAuthException

_LOGGER = logging.getLogger(__name__)


async def async_setup_entry(hass: HomeAssistant, config_entry: ConfigEntry) -> bool:
    """Set up Davey Lifeguard from a config entry."""

    try:
        hass.data.setdefault(DOMAIN, {})

        token = config_entry.data[CONF_TOKEN]
        refresh_token = config_entry.data[CONF_REFRESH_TOKEN]
        user_id = config_entry.data[CONF_USER_ID]

        def save_tokens(new_token: str, new_refresh_token: str) -> None:
            hass.config_entries.async_update_entry(
                config_entry,
                data={
                    **config_entry.data,
                    CONF_TOKEN: new_token,
                    CONF_REFRESH_TOKEN: new_refresh_token,
                },
            )

        try:
            davey_api = DaveyAPI(token, refresh_token, user_id, save_tokens)
            await davey_api.fetch_account_data()
        except DaveyAuthException as e:
            _LOGGER.error("Authentication failed: %s", e)
            config_entry.async_start_reauth(hass)
            return False

        davey_coordinator = DaveyCoordinator(hass, davey_api, config_entry)

        _LOGGER.debug("Setting up davey coordinator")
        _LOGGER.debug(davey_coordinator)

        hass.data[DOMAIN][config_entry.entry_id] = davey_coordinator

        await davey_coordinator.async_config_entry_first_refresh()
        await hass.config_entries.async_forward_entry_setups(config_entry, PLATFORMS)

        _LOGGER.info("Successfully set up Davey Lifeguard")
        return True
    except (ConfigEntryAuthFailed, ConfigEntryNotReady):
        raise
    except Exception as err:
        # let Home Assistant retry instead of giving up
        _LOGGER.exception("Failed to setup Davey Lifeguard")
        raise ConfigEntryNotReady(str(err)) from err


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Unload a config entry."""

    try:
        # report a failed unload instead of always True
        unload_ok = await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
        if unload_ok:
            hass.data[DOMAIN].pop(entry.entry_id, None)
            _LOGGER.info("Successfully unloaded Davey Lifeguard")
        return unload_ok
    except Exception:
        _LOGGER.exception("Failed to unload Davey Lifeguard")
        return False
