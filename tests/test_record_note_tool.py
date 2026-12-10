"""The note tool is listed as record_note, and its served text avoids reasoning wording."""

import importlib.util
import json
import re

import pytest

try:
    _has_mcp = importlib.util.find_spec("mcp") is not None
except (ValueError, ModuleNotFoundError):  # another test left a MagicMock in sys.modules
    _has_mcp = False


@pytest.mark.skipif(not _has_mcp, reason="mcp package not installed (CI)")
@pytest.mark.asyncio
async def test_record_note_replaces_record_thought() -> None:
    from a2a.mcp_server import list_tools

    tools = {t.name: t for t in await list_tools()}

    assert "record_note" in tools
    assert "record_thought" not in tools
    served = json.dumps({"description": tools["record_note"].description,
                         "schema": tools["record_note"].inputSchema})
    assert not re.search(r"(?i)thought|rationale|reasoning|deliberat", served)
