"""Audio-device descriptions and identity hints."""

from collections.abc import Sequence

DeviceDict = dict[str, float | int | str]


def device_key(info: DeviceDict) -> str:
    """Prefer a supplied persistent ID; the display-name fallback is not unique."""
    for field in STABLE_DEVICE_ID_FIELDS:
        if value := str(info.get(field, '')).strip():
            return f'{field}:{value}'
    return str(info['name'])


def input_device_index(devices: Sequence[DeviceDict], key: str) -> int:
    """Resolve a key against the full PortAudio list in the capture process."""
    matches = [
        i
        for i, d in enumerate(devices)
        if int(d['max_input_channels']) > 0 and device_key(d) == key
    ]
    if not matches:
        raise ValueError(f'Input device unavailable: {key}')
    if len(matches) > 1:
        raise ValueError(f'Ambiguous input device: {key}')
    return matches[0]


STABLE_DEVICE_ID_FIELDS = ('uid', 'unique_id', 'persistent_id', 'guid', 'identifier')
