"""Frame encoding helpers for the Rivulet wire protocol."""


def encode_frame(payload):
    """Encode a payload as a length-prefixed frame."""
    raise NotImplementedError
def decode_frame(buffer):
    """Decode a single frame from a byte buffer."""
    raise NotImplementedError
