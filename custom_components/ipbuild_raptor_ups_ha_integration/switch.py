"""Switch del firmware (aggiornamento automatico): POST /api/command."""
from __future__ import annotations

from typing import Any

from homeassistant.components.switch import SwitchEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import DOMAIN
from .entity import RaptorEntity


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    coordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities(
        RaptorSwitch(coordinator, desc)
        for desc in coordinator.entities
        if desc.get("platform") == "switch"
    )


class RaptorSwitch(RaptorEntity, SwitchEntity):
    @property
    def name(self) -> str | None:
        # il testo cambia con il firmware disponibile
        names = (self.coordinator.data or {}).get("names") or {}
        return names.get(self._ent_id) or self._attr_name

    @property
    def is_on(self) -> bool | None:
        raw = self._raw
        return None if raw is None else raw == "ON"

    async def async_turn_on(self, **kwargs: Any) -> None:
        await self.coordinator.async_command(self._ent_id, "ON")

    async def async_turn_off(self, **kwargs: Any) -> None:
        await self.coordinator.async_command(self._ent_id, "OFF")
