"""Voice speed policy shared by preview and episode-level voice overrides."""


def apply_dad_speed_floor(voices, variant=None):
    """Keep episode-level DAD overrides from silently undoing the faster delivery."""
    floor = 1.14 if variant == "short" else 1.12
    updated = dict(voices)
    dad = tuple(updated.get("DAD", ("am_michael", floor)))
    if len(dad) >= 2:
        updated["DAD"] = (dad[0], max(float(dad[1]), floor), *dad[2:])
    else:
        updated["DAD"] = (*dad, floor)
    return updated
