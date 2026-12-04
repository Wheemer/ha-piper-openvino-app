#!/usr/bin/env python3
"""Patch piper-tts to select ONNX Runtime OpenVINO provider by environment."""

from __future__ import annotations

from pathlib import Path
import site


OLD = '''        providers: list[Union[str, tuple[str, dict[str, Any]]]]
        if use_cuda:
'''

NEW = '''        providers: list[Union[str, tuple[str, dict[str, Any]]]]
        provider_name = os.environ.get("PIPER_ONNX_PROVIDER", "").strip()
        if provider_name == "OpenVINOExecutionProvider":
            device_type = os.environ.get("PIPER_OPENVINO_DEVICE", "GPU").strip() or "GPU"
            providers = [
                (
                    "OpenVINOExecutionProvider",
                    {"device_type": device_type},
                ),
                "CPUExecutionProvider",
            ]
            _LOGGER.info("Using OpenVINO provider: %s", device_type)
        elif use_cuda:
'''


def main() -> None:
    candidates = (
        Path(site_dir) / package / "voice.py"
        for package in ("piper_tts", "piper")
        for site_dir in site.getsitepackages()
    )

    for voice_py in candidates:
        if not voice_py.exists():
            continue

        text = voice_py.read_text(encoding="utf-8")
        if "PIPER_ONNX_PROVIDER" in text:
            return

        if "import os\n" not in text:
            if "import json\n" not in text:
                raise RuntimeError(f"Import anchor not found in {voice_py}")
            text = text.replace("import json\n", "import json\nimport os\n", 1)

        if text.count(OLD) != 1:
            raise RuntimeError(f"Expected one provider block in {voice_py}")

        patched = text.replace(OLD, NEW, 1)
        compile(patched, str(voice_py), "exec")
        voice_py.write_text(patched, encoding="utf-8")
        return

    raise RuntimeError("Could not find piper_tts/voice.py or piper/voice.py")


if __name__ == "__main__":
    main()
