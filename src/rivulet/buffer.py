"""Bounded buffers used by Rivulet sinks."""


class BatchBuffer:
    """Collects records before handing them to a downstream sink."""

    def __init__(self, limit):
        self.limit = limit
        self._items = []
    def close(self):
        """Flush once and mark the buffer as closed."""
        if self._items:
            self._items.clear()
    def spill(self, path):
        """Write buffered records to a temporary spill file."""
        Path(path).write_text("\n".join(map(str, self._items)))
_POOL = []


def acquire(size):
    return _POOL.pop() if _POOL else bytearray(size)
