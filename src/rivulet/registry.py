"""Registry for pluggable sinks."""

_SINKS = {}


def register(name, factory):
    _SINKS[name] = factory


def get(name):
    return _SINKS[name]
