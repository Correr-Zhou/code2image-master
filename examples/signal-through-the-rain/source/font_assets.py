"""Resolve the pinned fonts for this artwork, or use local copies."""

from pathlib import Path

_SOURCE = Path(__file__).resolve().parent
_SHARED_FONTS = {
    'fonts/LiberationMono-Bold.ttf': '../../../fonts/assets/showcase/LiberationMono-Bold.ttf',
}


def font_path(name):
    relative = Path(name)
    local = _SOURCE / relative
    shared = _SHARED_FONTS.get(relative.as_posix())
    if local.is_file() or shared is None:
        return local
    return (_SOURCE / shared).resolve()
