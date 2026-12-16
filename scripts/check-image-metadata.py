#!/usr/bin/env python3
"""Fail if an image carries metadata: GPS, camera, dates, author, software, XMP, IPTC...

Only the technical tags a browser needs to draw the image are allowed. Needs exiftool.
Usage: check-image-metadata.py [image ...]   (no arguments: every image tracked by git)
Clean an image: exiftool -all= -tagsfromfile @ -icc_profile -orientation -overwrite_original <img>
"""
import json
import subprocess
import sys

IMAGE_EXT = (".jpg", ".jpeg", ".png", ".gif", ".webp", ".tif", ".tiff", ".heic", ".avif")

# Groups exiftool is asked for: everything that can hold personal or device data
GROUPS = ["-EXIF:all", "-XMP:all", "-IPTC:all", "-GPS:all", "-Photoshop:all",
          "-MakerNotes:all", "-File:Comment", "-PNG:all", "-RIFF:all"]

# Technical tags, harmless: size, colour, gamma, resolution, orientation
ALLOWED = {
    "SourceFile", "ImageWidth", "ImageHeight", "BitDepth", "ColorType", "Compression",
    "Filter", "Interlace", "Gamma", "Palette", "SRGBRendering", "WhitePointX",
    "WhitePointY", "RedX", "RedY", "GreenX", "GreenY", "BlueX", "BlueY", "BackgroundColor",
    "Transparency", "SignificantBits", "PixelUnits", "PixelsPerUnitX", "PixelsPerUnitY",
    "ProfileName", "ExifImageWidth", "ExifImageHeight", "ColorSpace", "Orientation",
    "XResolution", "YResolution", "ResolutionUnit", "YCbCrPositioning", "ExifByteOrder",
    "VP8Version", "HorizontalScale", "VerticalScale", "AlphaPreprocessing", "AlphaFiltering",
    "AlphaCompression", "Animation", "BackgroundColor", "AnimationLoopCount", "ImageCount",
}


def tracked_images():
    out = subprocess.run(["git", "ls-files", "-z"], check=True, capture_output=True).stdout
    return [f for f in out.decode().split("\0") if f.lower().endswith(IMAGE_EXT)]


def main(paths):
    paths = [p for p in paths if p.lower().endswith(IMAGE_EXT)] if paths else tracked_images()
    if not paths:
        return 0
    result = subprocess.run(
        ["exiftool", "-j", "-a", "-s", "-m", "-q", "-q", *GROUPS, "--", *paths],
        capture_output=True, text=True,
    )
    if result.returncode not in (0, 1) or not result.stdout.strip():
        print(result.stderr, file=sys.stderr)
        return 2
    bad = 0
    for item in json.loads(result.stdout):
        found = sorted(k for k in item if k not in ALLOWED)
        if found:
            bad += 1
            print(f"{item['SourceFile']}: {', '.join(found)}")
    if bad:
        print(f"\n{bad} image(s) with metadata. Clean them with:\n"
              "  exiftool -all= -tagsfromfile @ -icc_profile -orientation -overwrite_original <img>",
              file=sys.stderr)
        return 1
    print(f"{len(paths)} image(s) without metadata")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
