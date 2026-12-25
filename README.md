<div align="center">

<a href="https://github.com/JDKamalakar/DMS-ScreenCapture_Toolbar">
    <img src="https://raw.githubusercontent.com/AvengeMedia/DankMaterialShell/f2df53afcd0870445e7f3cd45e91ac135a04442e/assets/danklogo.svg" alt="Toolbar Logo" title="Toolbar Logo" width="80"/>
</a>

# [DMS-ScreenCapture_Toolbar](#)

### Premium Screen Capture Management

A high-end, glassmorphic floating pill toolbar for DMS. Seamlessly switch between photo and video modes with tactile animations and dynamic, mode-aware controls.

[![DMS Compatible](https://img.shields.io/badge/DMS-Compatible-purple.svg?labelColor=27303D)](https://github.com/Dank-Material-Shell)
[![License](https://img.shields.io/badge/License-DMS-blue.svg?labelColor=27303D&color=0877d2)](https://github.com/DankMaterialShell)
[![Maintenance Status](https://img.shields.io/badge/Status-Maintained-green.svg?labelColor=27303D&color=946300)](https://github.com/JDKamalakar/DMS-ScreenCapture_Toolbar/graphs/commit-activity)

## Download

[![DMS Plugin Gallery](https://img.shields.io/badge/DMS-Plugin%20Gallery-06599d?style=flat-square&logo=linux&logoColor=white)](https://danklinux.com/plugins)

_Requires DMS 2.0 or higher._

## Requirements

To ensure all features work correctly, the following dependencies are recommended:

<details>
<summary><b>View System Dependencies</b></summary>
<div align="left">

- **DMS** 2.0 or higher.
- **slurp**: Required for **Interactive Mode** region selection.
- **grim**: Required for screen capturing.
- **gpu-screen-recorder**: Required for high-performance video recording.
- **ffmpeg**: Required for standalone audio recording and encoding.
- **pipewire**: Required for PipeWire audio capture and interactive microphone testing (`pw-record`/`pw-play`).
- **pulseaudio-utils**: Required for audio source resolution (`pactl`).
- **jq**: Required for automatic monitor detection in video mode (parses compositor JSON output).

```bash
# Debian/Ubuntu
sudo apt install slurp grim gpu-screen-recorder ffmpeg pipewire pulseaudio-utils jq
```

```bash
# Fedora
sudo dnf install slurp grim gpu-screen-recorder ffmpeg pipewire pulseaudio-utils jq
```

```bash
# Arch Linux
sudo pacman -S slurp grim gpu-screen-recorder ffmpeg pipewire libpulse jq
```

</div>
</details>

## Keyboard Shortcuts

<details>
<summary><b>View Keyboard Shortcuts</b></summary>
<div align="left">

The toolbar supports the following keyboard interactions when open:

- **`Space`**: Trigger capture or start/stop recording (configurable behavior).
- **`Ctrl + Space`**: Secondary capture mode (typically "Edit Mode", can be swapped or disabled in settings).
- **`Escape`**: Dismiss the toolbar.

If the editor pipe command is empty, the toolbar uses:

```bash
{ mkdir -p "$HOME/Pictures/Screenshots"; satty --filename - --output-filename "$HOME/Pictures/Screenshots/screenshot_$(date '+%Y-%m-%d_%H-%M-%S')_edit.png"; }
```

If `satty` is not installed, a notification is shown so you can install it or set a custom editor pipe command such as `swappy -f -`.

You can customize the power-user workflow in the settings:

- **Swap Shortcuts**: Exchange the functionality of `Space` and `Ctrl + Space`.
- **Disable Editor Shortcut**: Completely remove the `Ctrl + Space` interaction and UI hint.

</div>
</details>

## Controller Shortcuts <img src="https://img.shields.io/badge/BETA-0877d2?style=flat" alt="BETA" valign="middle">

<details>
<summary><b>View Controller Shortcuts</b></summary>
<div align="left">

The toolbar fully supports native gamepad and controller interactions without third-party mapping software:

- **`D-Pad Up` / `Left Stick Up`**: Open the Monitor Selection Popup.
- **`D-Pad Right` / `Left Stick Right`**: Open the Capture Delay Popup.
- **`D-Pad Down` / `Left Stick Down`**: Open Settings/Options Popup.
- **`D-Pad (All)` / `Left Stick (All)`**: Navigate focus across buttons, toggles, and dropdowns.
- **`LT / RT`**: Switch between Capture Modes (Photo / Video).
- **`LB / RB`**: Switch between Capture Types (Interactive / Monitor / All).
- **`A Button`**: Trigger capture, start/stop recording, or toggle the focused option.
- **`B Button`**: Dismiss the toolbar or close the currently active popup.
- **`Home / Guide`**: Stop an active screen recording (usable while the toolbar is hidden).

Includes native `evdev` controller support, Options menu navigation, and a configurable **Controller Open Mode** setting.

</div>
</details>

## Features

<div align="left">

- **Premium Glassmorphism**: Translucent, theme-aware "Floating Pill" design with configurable toolbar and recording pill opacity.
- **Multi-Monitor Recording Pill**: "Click-to-Move" logic with screen-aware positioning, allowing you to move the recording pill across connected displays.
- **Adaptive Theme Support**: Intelligent UI that dynamically flips icon and text colors between black and white based on your theme brightness for guaranteed visibility.
- **Smart Recording Pill**: A collapsible, high-frequency overlay that displays live recording duration and provides instant access to stop, pause, and screenshot actions.
- **Tactile Interaction**: Features playful 360° spins, tilt-and-jump micro-animations, and responsive ripple animations on every interactive element.
- **Dynamic Settings**: A context-aware popup bubble that automatically filters capture settings (FPS, Audio, Formats) based on your active mode (Photo vs. Video).
- **Flexible Recording Audio**: Record system output audio and microphone input independently.
- **Standalone Audio Recorder**: Optional audio recording capability supporting MP3, Opus, FLAC, WAV, AAC (M4A), and OGG formats with customizable quality presets.
- **Separate Output Settings**: Screenshots, video recordings, and audio recordings can use independent custom directories and filenames.
- **Versatile Capture**: Native support for interactive region selection, active monitor focus, full-workspace grabbing, scrolling stitched screenshot (`dms screenshot scroll`), and optional `slurp` + `grim` multi-monitor screenshots.
- **Scrolling Screenshot (Stitched)**: Seamlessly capture tall web pages and document lists with automatic scrolling capture and configurable scroll interval cadence (30–1000ms).
- **Configurable Capture Delay**: For non-interactive screenshot modes, a **Timer** icon allows choosing 3s, 5s, or 10s delays for capture, with an optional **Move Timer to Options Menu** toggle.
- **Freeze Screen**: Optional toggle in General Settings to freeze all displays when the toolbar opens and capture directly from the frozen frame.
- **Floating Capture Action Pill**: Optional **Show Capture Button** toggle adds a blurred floating action pill above the toolbar.
- **Annotate Shortcut Option**: **Replace Edit Shortcut with Annotate** toggle in General Settings, automatically disabled on DMS versions without `--annotate` support.
- **Per-Mode Memory & Audio Selector**: Remembers photo and video capture modes separately (`photoCaptureMode`, `videoCaptureMode`) and puts the audio source selector directly on the toolbar.
- **Power Workflow**: Lightning-fast controls with `Spacebar` to trigger captures, `Ctrl+Space` to send a screenshot to the editor, and `Escape` for instant dismissal.
- **Controller Support** <img src="https://img.shields.io/badge/BETA-0877d2?style=flat" alt="BETA" valign="middle">: Navigate, configure (including the Options menu), and capture entirely via gamepads and controllers using native `evdev` and IPC events with zero external mapping software.

</div>

## DMS Shortcut Setup

<div align="left">

To open the toolbar from a keyboard shortcut, add an entry in **DMS Settings** -> **Keyboard Shortcuts**:

- Type: `Run a program`
- Action: `dms ipc call screenCaptureToolbar toggle`

### IPC Commands

Run any command via `dms ipc call screenCaptureToolbar <command>`:

| Command | Use |
| :--- | :--- |
| `open` | Opens the capture toolbar overlay in the last GUI-selected mode. |
| `close` | Closes the capture toolbar overlay. |
| `toggle` | Toggles the capture toolbar overlay open/closed in the last GUI-selected mode. |
| `openScreenCapture` | Opens the toolbar in screenshot mode. |
| `openRecording` | Opens the toolbar in video recording mode. |
| `openVoice` | Opens the toolbar in audio/voice recording mode. |
| `debugCapture` | Saves a debug log to `~/Downloads/screenCaptureToolbar_debug_<timestamp>.log` and shows a toast. |
| `screenCaptureToggle` | Takes a screenshot immediately using the current mode and settings. |
| `screenCaptureToggleRegion` | Takes an interactive region screenshot (without changing the saved GUI mode). |
| `screenCaptureToggleWindow` | Takes a focused window screenshot (without changing the saved GUI mode). |
| `screenCaptureToggleScreen` | Takes a monitor screenshot (without changing the saved GUI mode). |
| `screenCaptureToggleFull` | Takes a focused full-screen screenshot (without changing the saved GUI mode). |
| `screenCaptureToggleAll` | Takes a combined all-outputs screenshot (without changing the saved GUI mode). |
| `screenCaptureToggleScroll` | Starts a scrolling screenshot capture (without changing the saved GUI mode). |
| `recordingToggle` | Starts video recording with the current mode, or stops it if video recording is already active. |
| `recordingToggleRegion` | Starts interactive region video recording, or stops it if video recording is already active. |
| `recordingToggleScreen` | Starts monitor video recording, or stops it if video recording is already active. |
| `recordingToggleAll` | Starts all-outputs/portal video recording, or stops it if video recording is already active. |
| `voiceToggle` | Starts audio recording with the current source, or stops it if audio recording is already active. |
| `voiceToggleMic` | Starts microphone-only audio recording, or stops it if audio recording is already active. |
| `voiceToggleSystem` | Starts system-audio-only recording, or stops it if audio recording is already active. |
| `voiceToggleBoth` | Starts combined mic + system audio recording, or stops it if audio recording is already active. |

</div>

## Multi-Monitor Screenshots

<div align="left">

Interactive screenshot capture can optionally use `slurp` and `grim` for region selection across displays. Enable **Multi-Monitor Screenshots** in settings to use this path. When disabled, screenshots keep using the standard `dms screenshot` behavior.

</div>

## Interface

<div align="center">
    <img src="assets/Screen_Recording_UI.png" width="49%" alt="Screen Recording UI"/>
    <img src="assets/Screenshot_UI.png" width="49%" alt="Screenshot UI"/>
</div>
<br>
<div align="center">
    <img src="assets/Recording_Pill_UI.png" width="30%" alt="Recording Pill Collapsed"/>
    <img src="assets/Recording_Pill_E_UI.png.png" width="60%" alt="Recording Pill Expanded"/>
</div>

## Configuration

<div align="center">
    <img src="assets/Settings.png" width="40%" alt="Settings"/>
</div>

## Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.

Before reporting a new issue, take a look at the [FAQ](https://github.com/JDKamalakar/DMS-ScreenCapture_Toolbar/wiki), the [changelog](https://github.com/JDKamalakar/DMS-ScreenCapture_Toolbar/releases) and the already opened [issues](https://github.com/JDKamalakar/DMS-ScreenCapture_Toolbar/issues).

### Credits

Built with ❤️ for the [DMS](https://github.com/DankMaterialShell) community.

<a href="https://github.com/JDKamalakar/DMS-ScreenCapture_Toolbar/graphs/contributors">
    <img src="https://contrib.rocks/image?repo=JDKamalakar/DMS-ScreenCapture_Toolbar" alt="Screen Capture Toolbar contributors" title="Screen Capture Toolbar contributors" width="100"/>
</a>

### Disclaimer

This application is an independent utility for DMS.

### 📜 License

Part of DMS. Check the main repository for license information.

</div>
