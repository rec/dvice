import pytest

from dvice.device import device_key, input_device_index


def test_device_key_prefers_stable_identity() -> None:
    assert device_key({'name': 'USB Audio', 'uid': 'first'}) == 'uid:first'
    assert device_key({'name': 'USB Audio'}) == 'USB Audio'


def test_input_index_follows_identity_after_reordering() -> None:
    devices = [
        {'name': 'USB Audio', 'max_input_channels': 2, 'uid': 'second'},
        {'name': 'USB Audio', 'max_input_channels': 2, 'uid': 'first'},
    ]
    assert input_device_index(devices, 'uid:first') == 1
    assert input_device_index(devices[::-1], 'uid:first') == 0
    with pytest.raises(ValueError, match='unavailable'):
        input_device_index(devices[:1], 'uid:first')


def test_name_must_identify_exactly_one_input() -> None:
    devices = [
        {'name': 'USB Audio', 'max_input_channels': 0},
        {'name': 'USB Audio', 'max_input_channels': 1},
    ]
    assert input_device_index(devices, 'USB Audio') == 1
    with pytest.raises(ValueError, match='Ambiguous'):
        input_device_index(devices + devices, 'USB Audio')
