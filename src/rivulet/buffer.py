"""Bounded buffers used by Rivulet sinks."""


class BatchBuffer:
    """Collects records before handing them to a downstream sink."""

    def __init__(self, limit):
        self.limit = limit
        self._items = []
