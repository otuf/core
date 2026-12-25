"""Tests for the Philips TV Ambilight light."""

from haphilipsjs import PhilipsTV
from pytest_homeassistant.common import MockConfigEntry

from homeassistant.const import STATE_ON
from homeassistant.core import HomeAssistant

LIGHT_ENTITY_ID = "light.philips_tv_ambilight"


async def test_light_with_ambilight(
    hass: HomeAssistant,
    mock_tv: PhilipsTV,
    mock_config_entry: MockConfigEntry,
) -> None:
    """Test the light is created when the TV has Ambilight modes."""
    mock_tv.ambilight_mode = "internal"

    assert await hass.config_entries.async_setup(mock_config_entry.entry_id)
    await hass.async_block_till_done()

    assert (state := hass.states.get(LIGHT_ENTITY_ID))
    assert state.state == STATE_ON


async def test_no_light_without_ambilight(
    hass: HomeAssistant,
    mock_tv: PhilipsTV,
    mock_config_entry: MockConfigEntry,
) -> None:
    """Test no light is created when the TV has no Ambilight modes."""
    mock_tv.ambilight_mode = "internal"
    mock_tv.ambilight_modes = []

    assert await hass.config_entries.async_setup(mock_config_entry.entry_id)
    await hass.async_block_till_done()

    assert hass.states.get(LIGHT_ENTITY_ID) is None
