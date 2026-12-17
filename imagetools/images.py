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


def to_grayscale_png(data: bytes) -> tuple[bytes, tuple[int, int]]:
    """Any image -> 8-bit grayscale PNG (same size). Returns (png bytes, (width, height))."""
    image = open_image(data)
    if image.mode in ("RGBA", "LA", "P"):  # put transparent parts on white first
        image = image.convert("RGBA")
        background = Image.new("RGBA", image.size, (255, 255, 255, 255))
        image = Image.alpha_composite(background, image)
    gray = image.convert("L")
    buffer = io.BytesIO()
    gray.save(buffer, format="PNG", optimize=True)
    return buffer.getvalue(), gray.size
