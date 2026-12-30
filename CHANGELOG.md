## v3.1.4

- `[fix]` Fixed video and audio recording **Stop** randomly failing due to stale `dms_recorder.state` PID races by isolating each recording with per-session state and cancel files
- `[fix]` Added zombie-safe PID liveness checks (`/proc/<pid>/stat`), executable identity verification (`/proc/<pid>/cmdline`), and a safe `/proc` cmdline fallback replacing the self-killing `pkill -f`
- `[fix]` Sent `SIGCONT` before `SIGINT` when stopping paused audio recordings so `ffmpeg` finalizes cleanly instead of escalating to `SIGKILL`
- `[fix]` Guarded `dms_recorder.pid` cleanup by PID ownership, unified stop/clipboard/notification into a single sequential script, and added cancellation during startup (`sleep`, `slurp`, portal, Bluetooth switch)
- `[fix]` Fixed portal `all`-mode `awk` to emit `STARTED` once while draining stderr, detected unexpected recorder exits (`EXITED:<code>`), only switched Bluetooth profiles when capturing mic, and re-resolved audio sources after profile switching
- `[fix]` Improved shell path quoting (`shellPathExpr`), toast path display (`expandHomeAbsolute`), `default_input`/missing mic handling, and IPC toggle handling for pending recordings

## v3.1.2

- `[feat]` Added **Freeze Screen** toggle in General Settings to freeze all displays when the toolbar opens and capture from the frozen frame
- `[feat]` Added **Move Timer to Options Menu** toggle in General Settings
- `[feat]` Added **Show Capture Button** toggle in General Settings for a blurred floating action pill above the toolbar
- `[feat]` Added **Replace Edit Shortcut with Annotate** toggle and disabled annotation options automatically on DMS versions without `--annotate` support
- `[feat]` Added per-mode capture type memory (`photoCaptureMode`, `videoCaptureMode`) and audio source selector directly on the toolbar
- `[feat]` Added mode-specific IPC commands (`screenCaptureToggle*`, `recordingToggle*`, `voiceToggle*`, `open*`, `debugCapture`)
- `[feat]` Added native `evdev` controller support with Options menu navigation and **Controller Open Mode** setting
- `[fix]` Fixed `--annotate=false` unknown flag error on DMS v2.1.2 and added `--annotate` support for non-region modes on newer DMS
- `[fix]` Fixed interactive region `slurp` + `gpu-screen-recorder` recording, portal handover timing, audio stop termination, and recording pill DMS font
- `[fix]` Fixed DMS infinite recursion hang (`syncCaptureModeForMedia`), multi-monitor annotation disable state, and audio settings blank spacer

## v3.1.0

- `[feat]` Added Freeze Screen on trigger, Move Timer to Options Menu, and Floating Capture Action Pill
- `[feat]` Added dedicated IPC calls and updated README with IPC command reference
- `[fix]` Fixed recording pill timer font to follow system/DMS fonts and waited for portal handover in `all` mode

## v3.0.2

- `[fix]` Migrated off deprecated widget shims to `D*` widgets (`DCommon/Widgets`)

## v3.0.1

- `[feat]` Added DUX/DMS native annotation mode support (`--annotate`)
- `[fix]` Fixed issue #31

## v3.0.0

- `[feat]` Initial v3 release with pill-shaped capture toolbar, screenshot/video/audio modes, recording pill, and DMS plugin settings
