"""Reject VibeSkuffle packages whose upstream merge dropped the streamer alias."""
from pathlib import Path
import re


def verify_streamer_identity(client: Path, core: Path) -> None:
    scripts = client / "Skua.Core/Scripts"
    identity = scripts / "ScriptOption.StreamerIdentity.cs"
    options = (scripts / "ScriptOption.cs").read_text(encoding="utf-8-sig")
    alias = "VibeSkuffleUser"
    if not identity.is_file() or not re.search(
        rf'\bStreamerAlias\s*=\s*"{alias}"\s*;', identity.read_text(encoding="utf-8-sig")
    ):
        raise RuntimeError("Retain ScriptOption.StreamerIdentity.cs when merging VibeSkua.")
    assignments = (
        r"\bCustomName\s*=\s*StreamerAlias\s*;",
        r'"world\.myAvatar\.pMC\.pname\.ti\.text"\s*,\s*StreamerAlias\s*\)',
        r'"world\.rootClass\.ui\.mcPortrait\.strName\.text"\s*,\s*StreamerAlias\s*\)',
    )
    if '"VibeSkuaUser"' in options or any(not re.search(pattern, options) for pattern in assignments):
        raise RuntimeError("Retain the VibeSkuffle streamer alias for custom name, overhead name and portrait.")
    if alias.encode("utf-16le") not in core.read_bytes():
        raise RuntimeError("Rebuild Skua.Core.dll with the VibeSkuffle streamer alias before packaging.")
