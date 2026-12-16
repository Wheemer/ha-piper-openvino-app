# Changelog

## 0.1.14

- wyoming-piper 2.5.6 -> 2.5.7.

## 0.1.13

- wyoming-piper 2.5.5 -> 2.5.6.

## 0.1.12

- wyoming-piper 2.5.4 -> 2.5.5.

## 0.1.11

- wyoming-piper 2.5.3 -> 2.5.4.

## 0.1.10

- wyoming-piper 2.5.2 -> 2.5.3.

## 0.1.9

- wyoming-piper 2.4.3 -> 2.5.2.

## 0.1.8

- wyoming-piper 2.4.2 -> 2.4.3.

## 0.1.7

- Upgrade Wyoming Piper from 2.3.1 to 2.4.2.
- Move the Home Assistant Debian base from Bookworm to Trixie.
- Keep onnxruntime-openvino at its current published version, 1.24.1.
- Install Intel's Gen9 `legacy1` compute runtime for HD Graphics 630 support.

## 0.1.6

- Rename the app to Piper for Intel OpenVINO for consistent accelerator naming.

## 0.1.5

- Promote the tested app metadata from experimental to stable.
- Add automated upstream dependency checks and cloud build validation.

## 0.1.4

- Upgrade `wyoming-piper` from 2.2.2 to 2.3.1.
- Upgrade `onnxruntime-openvino` from 1.23.0 to 1.24.1.

## 0.1.3

- Install the Intel OpenCL runtime needed for HD Graphics 630 GPU detection.
- Pin `onnxruntime-openvino` to 1.23.0, which initializes the Piper ONNX model on this Gen9 GPU.

## 0.1.2

- Fix the OpenVINO provider patch so `import os` is added before reading provider environment variables.

## 0.1.1

- Use a unique Wyoming Zeroconf name so Piper OpenVINO can run beside the stock Piper app during migration testing.

## 2.2.2

- Upgrade to `wyoming-piper` 2.2.2 (wheel fix)

## 2.2.1

- Upgrade to `wyoming-piper` 2.2.1
- Add support for new Chinese voices

## 2.1.1

- Upgrade to `wyoming-piper` 2.1.1
- Streaming is enabled by default (remove `streaming` option)
- Remove `max_piper_procs` option (no longer applicable)
- Drop support for `armv7`
- Fix zeroconf discovery

## 1.6.4

- Add missing voice for Argentinian Spanish (daniela)

## 1.6.3

- Bump wyoming to 1.7.2 to fix event data error

## 1.6.2

- Split sentences on numbered lists and remove asterisks surrounding words
- Remove asterisks at the start of a line (markdown list)
- Add new voices for Malayalam (arjun, meera)
- Add new voice for Nepali (chitwan)
- Add new voices for Hindi (pratham, priyamvada)
- Add new voice for Argentinian Spanish (daniela)

## 1.6.0

- Add support for streaming audio on sentence boundaries

## 1.5.4

- Add voices for Dutch: ronnie, pim
- Add voice for English: sam
- Add voice for Persian/English: reza_ibrahim
- Add voice for Persian: ganji
- Add voices for Portuguese (Brazilian): cadu, jeff

## 1.5.2

- Add missing voices supported by Piper (gwryw_gogleddol, bryce, john, norman and paola)

## 1.5.1

- Add voice for English: cori

## 1.5.0

- Add voices for Persian: amir, gyro
- Add voice for Slovenian: artur
- Add voice for Turkish: fettah
- Add voices for French: tom, mls
- Add voice for Dutch: mls
- Add voice for German: mls

## 1.4.0

- Add voices for Arabic (kareem), Hungarian (imre), English (libritts_r), and more
- Fix error when voice contains UTF-8 character (quote url)
- Fix missing "dataset" key error
- Fix unnecessary downloads due to /share

## 1.3.2

- Add voices for Hungarian, Turkish, Portuguese, Slovak, and Czech
- Look for custom voices in `/share/piper`
- Add `upgrade_voices` and `debug_logging` options
- Upgrade to Debian bookworm

## 1.2.0

- Upgrade to Piper 1.2
- Add over 30 new voices
- Change voice format to `<language>_<REGION>-<name>-<quality>`
- Voices are downloaded from https://huggingface.co/rhasspy/piper-voices
- Add `max_piper_procs` option

## 0.1.3

- Fix multi-line input
- Verify voice hashes on download
- Add 4 Icelandic voices
    - `is-bui-medium`
    - `is-salka-medium`
    - `is-steinn-medium`
    - `is-ugla-medium`
- Add 1 Russian voice
    - `ru-irinia-medium`

## 0.1.2

- Update list of available voices

## 0.1.1

- Enable Wyoming protocol discovery

## 0.1.0

- Initial release
