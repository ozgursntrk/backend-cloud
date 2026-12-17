"""Endpoints of Backend server 2.

    GET  /                  -> {"service": ..., "version": "X.Y.Z"}
    POST /get/resolution    -> {"width", "height", "resolution", "megapixels", "mode", ...}
    POST /convert/grayscale -> the same image in grayscale (image/png)

The image is sent as multipart form-data field "image" (what the Flutter app does)
or as the raw request body.
"""

import logging

from django.conf import settings
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_GET, require_POST

from .images import BadImage, resolution_info, to_grayscale_png

log = logging.getLogger("imagetools")


def uploaded_bytes(request) -> bytes:
    upload = request.FILES.get("image")
    return upload.read() if upload is not None else request.body


def client(request) -> str:
    return request.META.get("HTTP_X_FORWARDED_FOR") or request.META.get("REMOTE_ADDR", "?")


@require_GET
def health(request):
    return JsonResponse({"service": "backend-cloud", "version": settings.VERSION})


@csrf_exempt
@require_POST
def resolution(request):
    try:
        info = resolution_info(uploaded_bytes(request))
    except BadImage as exc:
        log.warning("resolution from %s: %s", client(request), exc)
        return JsonResponse({"error": str(exc)}, status=400)
    log.info("resolution from %s -> %s (%s, %d bytes)", client(request), info["resolution"],
             info["format"], info["size_bytes"])  # fmt: skip
    return JsonResponse(info)


@csrf_exempt
@require_POST
def grayscale(request):
    try:
        png, (width, height) = to_grayscale_png(uploaded_bytes(request))
    except BadImage as exc:
        log.warning("grayscale from %s: %s", client(request), exc)
        return JsonResponse({"error": str(exc)}, status=400)
    log.info("grayscale from %s -> %dx%d, %d bytes", client(request), width, height, len(png))
    response = HttpResponse(png, content_type="image/png")
    response["X-Image-Width"], response["X-Image-Height"] = str(width), str(height)
    return response
