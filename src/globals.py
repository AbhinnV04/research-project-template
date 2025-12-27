"""
Centralized global state.

Only immutable or config-derived values live here.
No logic. No defaults without config.
"""

CFG = None

def init_globals(cfg: dict):
    global CFG
    CFG = cfg
