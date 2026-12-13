# Chaos-2026-Public
Code for the 2026 - 2027 FLL Founders Edition Bioglow Challenge Season by team #76729 Chaos.exe.

## Table of Contents

- [Overview](#overview)
- [Project Structure](#project-structure)
- [Setup](#setup)
- [Configuring Your Robot](#configuring-your-robot)
- [Running Code on the Robot](#running-code-on-the-robot)
- [Writing a New Run](#writing-a-new-run)
- [Registering Your Run in the Master Program](#registering-your-run-in-the-master-program)
- [BaseRobot Method Reference](#baserobot-method-reference)
- [Calling Pybricks Built-in Functions Directly](#calling-pybricks-built-in-functions-directly)
- [Color Sensor Calibration](#color-sensor-calibration)
- [Conventions & Best Practices](#conventions--best-practices)
- [Troubleshooting](#troubleshooting)

## Overview

This template splits robot code into three layers so a whole team can work in parallel without stepping on each other's code:

1. **`utils.py`** — hardware wiring (ports, hub, motors, sensors) and low-level unit conversion (percent → mm/sec, degrees/sec, etc). You normally only touch this once per season/robot build.
2. **`BaseRobot.py`** — the shared driving/attachment/sensor API (`BaseRobot` class) that every run is built on. Add new reusable capabilities here.
3. **`run*.py`** — one file per run. Each run is a full program for one trip to the table, and can complete one or more missions along the way. Each teammate can own a run file without needing to understand the internals of `BaseRobot` or `utils`.

`masterProgram.py` ties it together: it runs on the hub, lets you pick a run with the hub buttons, and executes it.

## Project Structure

```
BaseRobot.py       # BaseRobot class: driveForDistance, turnInPlace, attachment motors, etc.
utils.py            # Hardware config (ports, hub) + Rescale*() helper functions
masterProgram.py    # Runs on the hub; lets you select and execute a run
requirements.txt    # Python dependencies (pybricks, pybricksdev)
runTemplate.py     # Copy this file to start a new run
run1.py            # The four runs registered in masterProgram.py
run2.py
run3.py
run4.py
```

## Setup

1. Install [Python 3.12+](https://www.python.org/) and create/activate the virtual environment. `.venv/` is not committed (it is in `.gitignore`), so each machine creates its own:
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
2. Install the [Pybricks firmware](https://pybricks.com/install/) on your SPIKE Prime hub (this template targets Pybricks `3.6.1`; see `CURRENT_PYBRICKS_VERSION` in `BaseRobot.py`).
3. Pair your SPIKE Prime hub over Bluetooth with your computer. Code is deployed over Bluetooth with `pybricksdev` (installed from `requirements.txt`).

## Configuring Your Robot

All hardware wiring lives in `utils.py`. Update these to match your physical robot:

```python
LEFT_DRIVE_MOTOR = Motor(Port.E)
RIGHT_DRIVE_MOTOR = Motor(Port.F)

LEFT_ATTACHMENT_MOTOR = Motor(Port.C)
RIGHT_ATTACHMENT_MOTOR = Motor(Port.D)

LEFT_COLOR_SENSOR = ColorSensor(Port.A)
RIGHT_COLOR_SENSOR = ColorSensor(Port.B)

TIRE_DIAMETER: int = 56  # mm — 56 or 88 depending on your wheels
AXLE_TRACK: int = 103    # mm — distance between the two drive wheels
```

Pass your hub's Bluetooth name with `--name` when you deploy, so `pybricksdev` can find it:

```powershell
.venv\Scripts\pybricksdev run ble --name RobotAlpha masterProgram.py
```

## Running Code on the Robot

Deploy from the repository root with `pybricksdev`, passing your hub's Bluetooth name:

```powershell
# a single run file, for quick testing of one run
.venv\Scripts\pybricksdev run ble --name RobotAlpha run1.py

# the full run-select program
.venv\Scripts\pybricksdev run ble --name RobotAlpha masterProgram.py
```

Every run file can also be run standalone (see below) for isolated testing without going through `masterProgram.py`.

On the hub, once `masterProgram.py` is running:
- **Left button** — cycle to the previous run
- **Right button** — cycle to the next run
- **Center button** — execute the selected run (shown as a number on the hub display)
- Hub light glows **red** when the battery is low, **green** otherwise.

## Writing a New Run

Every run is its own file at the top level of the repo, following one required format: a `run(br)` function containing your run's logic, plus a fixed footer so the file can also run standalone. A run's logic can be a single mission or a whole sequence of missions chained together in one trip to the table.

1. **Copy the template:**
   ```powershell
   Copy-Item runTemplate.py myRunName.py
   ```
2. **Fill in `run(br)`** with your run's steps, using `br` (a `BaseRobot` instance) to drive, turn, and control attachments. Chain as many missions together as make sense for one trip:

   ```python
   from BaseRobot import *

   # Describe what mission(s) this run accomplishes, how the robot should
   # be aligned in home, and any setup needed (attachments loaded, arm
   # position, etc.)
   def run(br: BaseRobot):
       br.waitForForwardButton()          # wait for confirmation before starting

       # Mission 1: ...
       br.driveForDistance(distance=300, speedPct=70)
       br.turnInPlace(angle=90)
       br.moveLeftAttachmentMotorForDegrees(degrees=180)

       # Mission 2: ...
       br.driveForDistance(distance=-150, speedPct=50)

   # Leave everything below here unchanged — it lets the file run standalone.
   if __name__ == "__main__":
       br = BaseRobot()
       run(br)
   ```

3. **Keep the boilerplate at the bottom untouched.** It's what lets you test a single run directly (via the "Run on my robot" task, targeting just that file) without wiring it into `masterProgram.py` first.
4. **Write good comments at the top of `run()`** describing which mission(s) the run accomplishes, how the robot should be positioned at the start ("home"), and any manual setup (e.g., "load the arm with the game piece before starting").

## Registering Your Run in the Master Program

Once your run works standalone, add it to `masterProgram.py` so it shows up in the on-hub run selector:

```python
import runTemplate
import myRunName                                   # 1. import your new run

br: BaseRobot = BaseRobot()

runs = [runTemplate, myRunName]                    # 2. add it to the runs list
runNames = [1, 2]                                  # 3. add a display number (shown on the hub)
```

- `runs` and `runNames` must stay the same length and in the same order — `runNames[i]` is the number shown on the hub display for `runs[i]`.
- Pick display numbers that are meaningful to your team (e.g., which mission(s) that run covers in the season's challenge).
- Each entry in `runs` must expose a `run(br)` function — that's the whole contract of the format.

## BaseRobot Method Reference

All methods below are called on a `BaseRobot` instance (conventionally named `br`). Each has a short **snippet** name for editors with snippet support.

| Method | Snippet | Purpose |
|---|---|---|
| `driveForDistance(distance, speedPct=80, then=Stop.BRAKE, gyro=True, accelerationPct=7, wallsquare=False, waiting=True)` | `dfd` | Drive straight a given distance (mm). |
| `driveForMillis(millis, speedPct=80, gyro=True, accelerationPct=7)` | `dfm` | Drive straight for a duration (ms). |
| `turnInPlace(angle, speedPct=45, gyro=True, waiting=True, then=Stop.BRAKE, accelerationPct=45)` | `tip` | Turn in place by an angle (degrees; +right/-left). |
| `curve(radius, angle, speedPct=80, then=Stop.BRAKE, waiting=True, gyro=True, accelerationPct=45)` | `cur` | Drive a curve given a radius and sweep angle. |
| `driveArcDist(radius, dist, speedPct=80, accelerationPct=7, gyro=True, then=Stop.BRAKE, waiting=True)` | `dad` | Drive an arc for a specific arc-length distance. |
| `moveLeftAttachmentMotorForDegrees(degrees, speedPct=90, waiting=True)` | `lmd` | Turn the left attachment motor by degrees. |
| `moveLeftAttachmentMotorForMillis(millis, speedPct=90, waiting=True)` | `lmm` | Run the left attachment motor for a duration. |
| `moveLeftAttachmentMotorUntilStalled(speedPct=90, stallPct=50)` | `lams` | Run the left attachment motor until it stalls (hits torque limit). |
| `moveRightAttachmentMotorForDegrees(degrees, speedPct=90, waiting=True)` | `rmd` | Turn the right attachment motor by degrees. |
| `moveRightAttachmentMotorForMillis(millis, speedPct=90, waiting=True)` | `rmm` | Run the right attachment motor for a duration. |
| `moveRightAttachmentMotorUntilStalled(speedPct=90, stallPct=50)` | `rams` | Run the right attachment motor until it stalls. |
| `waitForMillis(millis)` | `wfm` | Pause for a duration (ms). |
| `waitForForwardButton()` | `wfb` | Pause until the hub's LEFT button is pressed. |
| `waitForBackButton()` | `wbb` | Pause until the hub's RIGHT button is pressed. |

Notes that apply across most drive methods:
- `speedPct` / `accelerationPct` are percentages (roughly 1–100), rescaled internally to real motor units via the `Rescale*()` helpers in `utils.py`.
- `then` controls what the motors do after the move completes: `Stop.BRAKE`, `Stop.HOLD`, `Stop.COAST`, or `Stop.NONE` (use `NONE` when chaining moves together).
- `waiting=False` lets you kick off a move and immediately continue to the next line (e.g., start driving while also moving an attachment).
- `gyro=True` uses the hub's gyro to keep the driveBase driving straight/on-heading; set `gyro=False` when wall-following or when gyro drift is undesired.

See the full docstrings in `BaseRobot.py` for detailed argument descriptions and examples on each method.

## Calling Pybricks Built-in Functions Directly

`BaseRobot` only wraps the driving/attachment/waiting operations runs need most often. For anything else — reading a sensor value, checking gyro heading, showing an icon on the hub, playing a sound, precise single-motor control — call the underlying [Pybricks API](https://docs.pybricks.com/) directly. You don't need any extra imports to do this: `runTemplate.py` (and every run copied from it) already starts with `from BaseRobot import *`, which pulls in everything `BaseRobot.py` imports from Pybricks — `Motor`, `ColorSensor`, `DriveBase`, `PrimeHub`, `wait`, `version`, and the parameter enums `Port`, `Direction`, `Axis`, `Side`, `Stop`, `Color`, `Button`, `Icon`.

Every hardware object `BaseRobot` builds is a plain Pybricks object stored on `br`, so any method documented in the Pybricks API reference works on it as-is:

| Attribute on `br` | Pybricks type | Docs |
|---|---|---|
| `br.hub` | `PrimeHub` | [hubs](https://docs.pybricks.com/en/latest/hubs/primehub.html) |
| `br.driveBase` | `DriveBase` | [robotics.DriveBase](https://docs.pybricks.com/en/latest/robotics.html) |
| `br.leftDriveMotor`, `br.rightDriveMotor` | `Motor` | [pupdevices.Motor](https://docs.pybricks.com/en/latest/pupdevices/motor.html) |
| `br.leftAttachmentMotor`, `br.rightAttachmentMotor` | `Motor` | [pupdevices.Motor](https://docs.pybricks.com/en/latest/pupdevices/motor.html) |
| `br.leftColorSensor`, `br.rightColorSensor` | `ColorSensor` | [pupdevices.ColorSensor](https://docs.pybricks.com/en/latest/pupdevices/colorsensor.html) |

Some common examples you can drop straight into a `run(br)`:

```python
# Read sensor / motor state instead of just commanding a move
angle = br.leftAttachmentMotor.angle()          # current motor angle, degrees
heading = br.hub.imu.heading()                  # current gyro heading, degrees
color = br.leftColorSensor.color()               # detected Color enum value
travelled = br.driveBase.distance()               # mm driven since last reset()

# Direct motor control that BaseRobot doesn't wrap
br.leftAttachmentMotor.run(500)                   # run at a raw deg/sec speed, don't wait
br.leftAttachmentMotor.hold()                     # actively hold the current position
br.leftAttachmentMotor.reset_angle(0)             # zero out the motor's angle counter

# Hub feedback
br.hub.light.on(Color.GREEN)                      # set the hub's status light
br.hub.display.icon(Icon.HAPPY)                    # show an icon on the hub's LED matrix
br.hub.speaker.beep()                              # play a tone

# From pybricks.tools, already imported via `from BaseRobot import *`
wait(250)                                          # low-level pause (what waitForMillis wraps)
```

If you need a Pybricks class or function that isn't already pulled in by `from BaseRobot import *` (e.g. `StopWatch`, as used in `masterProgram.py`), import it explicitly at the top of your run file, the same way you would in any Python file:

```python
from pybricks.tools import StopWatch
```

## Color Sensor Calibration

`BaseRobot.__init__` defines custom HSV color profiles (`Color.SENSOR_RED`, `Color.SENSOR_BLUE`, etc.) tuned for the current field/lighting, and maps each to a default Pybricks color (`br.myColor2DefaultColorDict`) for hub light feedback. If you re-calibrate for a new field or lighting setup:

1. Use a color-test utility program to read raw HSV values from `br.leftColorSensor` / `br.rightColorSensor`.
2. Update the corresponding `Color.SENSOR_*` values in `BaseRobot.py`.
3. Only keep colors in `self.sensorColors` that your runs actually use — extra colors increase the chance of misdetection.

## Conventions & Best Practices

- **One run per file** at the repo root, always exposing a `run(br: BaseRobot)` function — that's the entire contract the format relies on. A run may contain more than one mission; group the mission's steps together and comment where each one starts.
- **Never edit the standalone-run footer** (`if __name__ == "__main__": ...`) at the bottom of a run file — it's what makes each run independently runnable and testable.
- **Comment the top of `run()`** with which mission(s) the run does, the robot's starting position/heading, and any pre-run setup.
- **Add new shared robot behavior to `BaseRobot.py`**, not into individual run files — if two runs need the same helper, it belongs on the class.
- **Don't hand-edit rescaled constants in run files.** Use `speedPct`/`accelerationPct` percentages; the `Rescale*()` functions in `utils.py` handle unit conversion.
- **Test runs standalone first** (`.venv\Scripts\pybricksdev run ble --name <hub> run1.py`) before wiring them into `masterProgram.py`.
- **Keep `runs` and `runNames` in `masterProgram.py` in sync** — same length, same order.

## Troubleshooting

- **"Expected Pybricks version ..." printed at startup** — your hub firmware doesn't match `CURRENT_PYBRICKS_VERSION` in `BaseRobot.py`. Reflash the hub or update the constant once your team standardizes on a new firmware version.
- **Robot drifts off a straight line** — check `gyro=True` is set (default) and that `AXLE_TRACK`/`TIRE_DIAMETER` in `utils.py` match your physical robot.
- **`pybricksdev` can't find the hub** — confirm the `--name` you pass matches the hub's Bluetooth name exactly, and that the hub is powered on and in range.
