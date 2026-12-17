from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import SimpleTestCase

from .helpers import png_bytes


class HealthTests(SimpleTestCase):
    def test_health_shows_version(self):
        body = self.client.get("/").json()
        self.assertEqual(body["service"], "backend-cloud")
        self.assertIn("version", body)


class ResolutionTests(SimpleTestCase):
    def test_multipart_upload(self):
        image = SimpleUploadedFile("art.png", png_bytes(512, 256), content_type="image/png")
        body = self.client.post("/get/resolution", {"image": image}).json()
        self.assertEqual((body["width"], body["height"]), (512, 256))
        self.assertEqual(body["resolution"], "512x256")
        self.assertEqual(body["format"], "PNG")

    def test_raw_body_and_trailing_slash(self):
        response = self.client.post(
            "/get/resolution/", data=png_bytes(10, 20), content_type="image/png"
        )
        self.assertEqual(response.json()["resolution"], "10x20")

    def test_not_an_image(self):
        response = self.client.post("/get/resolution", data=b"hello", content_type="text/plain")
        self.assertEqual(response.status_code, 400)

    def test_get_is_not_allowed(self):
        self.assertEqual(self.client.get("/get/resolution").status_code, 405)
