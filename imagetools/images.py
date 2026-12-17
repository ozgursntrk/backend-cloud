"""Image helpers: bytes in, information or new bytes out (no Django here)."""

import io

from PIL import Image, UnidentifiedImageError


class BadImage(ValueError):
    """The uploaded bytes are not an image Pillow can open."""


def open_image(data: bytes) -> Image.Image:
    if not data:
        raise BadImage("No image was sent")
    try:
        image = Image.open(io.BytesIO(data))
        image.load()
    except (UnidentifiedImageError, OSError) as exc:
        raise BadImage("The file is not a valid image") from exc
    return image


def resolution_info(data: bytes) -> dict:
    image = open_image(data)
    width, height = image.size
    return {
        "width": width,
        "height": height,
        "resolution": f"{width}x{height}",
        "megapixels": round(width * height / 1_000_000, 3),
        "mode": image.mode,
        "format": image.format,
        "size_bytes": len(data),
    }
