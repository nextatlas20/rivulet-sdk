"""Windowing and watermark helpers for Rivulet streams."""


def tumbling_window(events, size):
    """Group events into fixed-size tumbling windows."""
    raise NotImplementedError
def windowed_aggregate(events, size, reducer):
    """Aggregate events per window using the supplied reducer."""
    return [reducer(list(window)) for window in tumbling_window(events, size)]
def advance_watermarks(checkpoints):
    """Apply watermark advances for a batch of checkpoints at once."""
    return max(checkpoints, default=None)
def window_bounds(index, size):
    start = index * size
    return start, start + size
