"""Explicit, non-secret model configuration. Never read a target's config implicitly."""
import json
import re
from pathlib import Path


ROLES = ("leader", "developer", "reviewer")
DEFAULT_MODEL = "gpt-6.3-astra"
DEFAULT_EFFORT = "ultra"


def _unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate config key: {key}")
        result[key] = value
    return result


def _fields(data, allowed, at):
    if not isinstance(data, dict):
        raise ValueError(f"{at} must be a JSON object")
    extra = data.keys() - set(allowed)
    if extra:
        raise ValueError(f"Unknown {at} fields: {', '.join(sorted(extra))}")


def models(config=None, *, model=None, effort=None):
    """Resolve builtins < file defaults < role-specific overrides < explicit CLI flags."""
    if isinstance(config, Path):
        config = json.loads(config.read_text(encoding="utf-8-sig"), object_pairs_hook=_unique)
        if config is None:
            raise ValueError("Configuration must be a JSON object")
    data = {} if config is None else config
    _fields(data, ("model", "effort", "roles"), "config")
    roles = data.get("roles", {})
    _fields(roles, (*ROLES, "intake"), "roles")
    if "intake" in roles:
        if "leader" in roles:
            raise ValueError("Specify only roles.leader, not both leader and intake")
        roles = dict(roles)
        roles["leader"] = roles.pop("intake")
    defaults = dict(model=data.get("model", DEFAULT_MODEL), effort=data.get("effort", DEFAULT_EFFORT))
    overrides = {k: v for k, v in (("model", model), ("effort", effort)) if v is not None}
    result = {}
    for role in ROLES:
        role_config = roles.get(role, {})
        _fields(role_config, defaults, role)
        for layer in (defaults, role_config, overrides):
            for field, value in layer.items():
                # Only pass a single model token and a plain TOML string to Codex.
                pattern = r"[A-Za-z0-9][A-Za-z0-9._:/+-]{0,159}" if field == "model" else r"[a-z][a-z0-9_-]{0,31}"
                if not isinstance(value, str) or not re.fullmatch(pattern, value):
                    raise ValueError(f"Invalid {role}.{field}")
        result[role] = defaults | role_config | overrides
    return result
