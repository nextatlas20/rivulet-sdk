import rivulet.codec as codec


def test_encode_frame_exists():
    assert hasattr(codec, "encode_frame")
