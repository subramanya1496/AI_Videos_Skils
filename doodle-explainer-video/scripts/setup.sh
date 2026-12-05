#!/bin/sh
# Usage: sh setup.sh [ASSETS_DIR]   (default ./assets)
# Installs Python deps and downloads Kokoro TTS model files + two open-licensed handwriting fonts.
# The sandbox only reaches pip and GitHub, so everything comes from there.
set -e
A="${1:-assets}"
mkdir -p "$A/models" "$A/fonts"
pip install --break-system-packages -q kokoro-onnx soundfile pillow numpy
R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -s "$A/models/kokoro.onnx" ] || curl -sL -o "$A/models/kokoro.onnx" $R/kokoro-v1.0.onnx
[ -s "$A/models/voices.bin" ] || curl -sL -o "$A/models/voices.bin" $R/voices-v1.0.bin
F=https://raw.githubusercontent.com/google/fonts/main/ofl
[ -s "$A/fonts/PatrickHand-Regular.ttf" ] || curl -sL -o "$A/fonts/PatrickHand-Regular.ttf" $F/patrickhand/PatrickHand-Regular.ttf
[ -s "$A/fonts/CaveatBrush-Regular.ttf" ] || curl -sL -o "$A/fonts/CaveatBrush-Regular.ttf" $F/caveatbrush/CaveatBrush-Regular.ttf
ls -la "$A/models" "$A/fonts"
