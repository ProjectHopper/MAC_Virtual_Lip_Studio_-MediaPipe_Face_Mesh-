# M·A·C Virtual Lip Studio

Real-time virtual lipstick try-on in Python. Uses your webcam and MediaPipe Face Mesh (468+ landmarks) to
paint 12 lip shades on your lips. Turn your head left or right to change shade. Everything runs locally;
no video leaves your machine.

## Features

- Live face tracking with MediaPipe Face Mesh
- 12 shades with per-shade finish and opacity, loaded from a CSV
- Soft-edged lip mask with a gloss highlight
- Head-turn gesture to switch shades, with automatic per-user calibration
- Keyboard controls as a fallback

## Quick start

```bash
cd mac_lip_studio
pip install -r requirements.txt
cd src
python -m lip_studio
```

Allow camera access when prompted. Keep your face in frame for about a second while it calibrates
("Calibrating…" in the top-left), then turn your head to change shades.

## Controls

| Input | Action |
|---|---|
| Turn head right (on screen) | Next shade |
| Turn head left (on screen) | Previous shade |
| `D` / Right arrow | Next shade |
| `A` / Left arrow | Previous shade |
| `Q` / `Esc` | Quit |

If the turn direction feels backwards, flip the sign in `gesture.py`.

## Project layout

```
mac_lip_studio/
  data/shades.csv            Shade catalog (name, hex, finish, opacity)
  requirements.txt
  src/lip_studio/
    config.py                All tunable parameters (frozen dataclasses)
    shades.py                CSV loading and validation
    tracking.py              MediaPipe wrapper -> numpy landmarks
    yaw.py                   Head yaw: smoothing + personal baseline calibration
    gesture.py               Turn-gesture state machine (cooldown + direction lock)
    render.py                Vectorized alpha-mask lip rendering
    app.py                   Capture -> track -> yaw -> gesture -> render -> display loop
    __main__.py              Entry point
  tests/test_logic.py        Unit tests for shades, yaw, gesture
```

## Pipeline

```
camera frame -> mirror -> FaceTracker (landmarks)
                              |
                      YawEstimator (smooth, calibrate, delta)
                              |
                      TurnGesture (threshold, cooldown, lock) -> shade index
                              |
                  apply_lipstick (mask, blend, gloss) -> window
```

## Configuration

- **Shades:** edit `data/shades.csv`. Columns: `name,hex,finish,opacity` (hex like `#c0032f`, opacity 0 to 1).
  Rows are validated on load.
- **Behavior:** edit the defaults in `src/lip_studio/config.py`:
  - `GestureConfig.turn_threshold`: how far you must turn (default 0.16)
  - `GestureConfig.cooldown_s`: delay between changes (default 0.9 s)
  - `YawConfig.calibration_frames`: frames used to learn your neutral pose (default 20)
  - `RenderConfig.gloss_strength`, `mask_blur_px`: look of the lips
  - `CameraConfig.index`: which camera to use

## Tests

```bash
cd mac_lip_studio
python -m pytest tests
```

## Troubleshooting

- **Camera access failed:** check OS camera permissions and try `CameraConfig.index = 1`.
- **Shades change by themselves:** raise `turn_threshold`, or hold still during calibration.
- **Lips misaligned in poor light:** improve lighting or lower the detection confidence in `TrackerConfig`.

## Notes

Shade names and colors are approximations for demo purposes. They are not official product color data.
