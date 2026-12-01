"""Diagnostics carry the cluster's answers with every name, address and token redacted."""

from __future__ import annotations

import json

from pytest_homeassistant.common import MockConfigEntry
from pytest_homeassistant.test_util.aiohttp import AiohttpClientMocker

from custom_components.dnscore.diagnostics import async_get_config_entry_diagnostics
from homeassistant.core import HomeAssistant

from .common import (
    HEARD_ID,
    HEARD_IP,
    NODES,
    SERVER_NAME,
    TOKEN,
    TOKEN_NAME,
    heard,
    mock_cluster,
    view_hearing,
)


async def test_diagnostics_redacted(
    hass: HomeAssistant, init_integration: MockConfigEntry
) -> None:
    result = await async_get_config_entry_diagnostics(hass, init_integration)
    text = json.dumps(result)
    assert result["cluster"]["available"] is True
    assert set(result["nodes"]) == {"node_0", "node_1", "node_2"}
    assert result["nodes"]["node_0"]["stats"]["dns_queries_total"] > 0
    for secret in (TOKEN, TOKEN_NAME, SERVER_NAME, "example.com", "02:00:5e"):
        assert secret not in text, secret
    for node in NODES.values():
        assert node.ip not in text
        assert node.host_name not in text
        assert node.node_id not in text


async def test_diagnostics_redact_heard_boards(
    hass: HomeAssistant,
    mock_config_entry: MockConfigEntry,
    aioclient_mock: AiohttpClientMocker,
) -> None:
    """A board heard but not a member is in the raw answers: redacted too."""
    mock_cluster(
        aioclient_mock,
        overrides={
            (n, "/api/cluster/status"): (200, view_hearing(n, heard())) for n in NODES
        },
    )
    mock_config_entry.add_to_hass(hass)
    await hass.config_entries.async_setup(mock_config_entry.entry_id)
    await hass.async_block_till_done()
    text = json.dumps(await async_get_config_entry_diagnostics(hass, mock_config_entry))
    assert HEARD_IP not in text
    assert HEARD_ID not in text
