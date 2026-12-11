#!/bin/bash
# Bulut çalışma alanında tek seferlik kurulum
pip install --break-system-packages -q pycairo onnxruntime kokoro-onnx soundfile numpy pillow
mkdir -p /home/claude/dl_tts/kokoro && cd /home/claude/dl_tts/kokoro
for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  [ -s "$f" ] || curl -sSL -o "$f" https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f
done
pip install --break-system-packages -q piper-tts
mkdir -p /home/claude/dl_tts/piper && cd /home/claude/dl_tts/piper
# Türkçe Piper sesleri (HuggingFace kapalı olduğu için GitHub aynalarından)
[ -s tr_TR-fahrettin-medium.onnx ] || { curl -sSL -o tr_TR-fahrettin-medium.onnx https://raw.githubusercontent.com/kzorluoglu/Audio-Service/main/voices/tr_TR-fahrettin-medium.onnx; curl -sSL -o tr_TR-fahrettin-medium.onnx.json https://raw.githubusercontent.com/kzorluoglu/Audio-Service/main/voices/tr_TR-fahrettin-medium.onnx.json; }
[ -s tr_TR-fettah-medium.onnx ] || { curl -sSL -o tr_TR-fettah-medium.onnx https://raw.githubusercontent.com/benahmetcelik/ShortsCrafter/main/pipper/tr_TR-fettah-medium.onnx; curl -sSL -o tr_TR-fettah-medium.onnx.json https://raw.githubusercontent.com/benahmetcelik/ShortsCrafter/main/pipper/tr_TR-fettah-medium.onnx.json; }
pip install --break-system-packages -q bpy==5.3.1 opencv-python-headless
echo "kurulum tamam"
