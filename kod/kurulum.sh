#!/bin/bash
# Bulut çalışma alanında tek seferlik kurulum
pip install --break-system-packages -q pycairo onnxruntime kokoro-onnx soundfile numpy pillow
mkdir -p /home/claude/dl_tts/kokoro && cd /home/claude/dl_tts/kokoro
for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  [ -s "$f" ] || curl -sSL -o "$f" https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f
done
echo "kurulum tamam"
