import io

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import SimpleTestCase
from PIL import Image

from .helpers import png_bytes


class GrayscaleTests(SimpleTestCase):
    def test_color_image_becomes_gray_with_same_size(self):
        image = SimpleUploadedFile("art.png", png_bytes(40, 30, (200, 30, 30)), "image/png")
        response = self.client.post("/convert/grayscale", {"image": image})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "image/png")
        gray = Image.open(io.BytesIO(response.content))
        self.assertEqual(gray.mode, "L")
        self.assertEqual(gray.size, (40, 30))
        self.assertEqual(response["X-Image-Width"], "40")

    def test_transparent_png(self):
        buffer = io.BytesIO()
        Image.new("RGBA", (8, 8), (0, 0, 0, 0)).save(buffer, format="PNG")
        response = self.client.post("/convert/grayscale/", data=buffer.getvalue(),
                                    content_type="image/png")  # fmt: skip
        self.assertEqual(Image.open(io.BytesIO(response.content)).getpixel((0, 0)), 255)

    def test_not_an_image(self):
        response = self.client.post("/convert/grayscale", data=b"x", content_type="text/plain")
        self.assertEqual(response.status_code, 400)
