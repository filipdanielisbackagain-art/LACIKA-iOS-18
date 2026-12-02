# Audio investigation — temporarily deferred

## Android-side findings already collected

- Audio policy exposed speaker output: `AUDIO_DEVICE_OUT_SPEAKER`.
- Built-in microphone input: `AUDIO_DEVICE_IN_BUILTIN_MIC`.
- Wired headphone output: `AUDIO_DEVICE_OUT_WIRED_HEADPHONE`.
- AudioFlinger showed PCM 16-bit HAL streams and PCM float processing on some output threads.
- Telephony transmit output paths were also present in the Android audio service.

## Unknowns

The exact audio codec, amplifier, DSP, bus topology, microphone routing and board-level audio component identifiers have not been established.

## Project status

**Audio investigation is temporarily deferred at the user's request.** Keep it listed as incomplete, not failed. No native XNU audio driver is implemented or tested. Resume with read-only hardware identification when the project returns to audio.
