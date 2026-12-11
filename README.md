# ROS 2 Hand-Controlled Pick and Place

A small ROS 2 Humble project with two Python packages:

| Package | Node | What it does |
|---|---|---|
| `hand_detector` | publisher | Reads a video (or webcam, or keyboard), detects if the palm is open or closed with MediaPipe, publishes on `/hand_state` |
| `gripper_listener` | subscriber | Reads `/hand_state` and acts like a robot gripper: closed hand = **PICK**, open hand = **PLACE** |

```
 [video / webcam / keyboard] --> hand_detector --(/hand_state, std_msgs/Int32)--> gripper_listener --> PICK / PLACE
```

Values on `/hand_state`: `0` = no hand, `1` = open, `2` = closed.

## Requirements
- Ubuntu 22.04 with ROS 2 Humble
- Python libraries:
  ```bash
  sudo apt install python3-pip python3-opencv
  pip3 install "mediapipe==0.10.14" "numpy<2"
  ```

## Build
```bash
cd ~/ros2_ws
colcon build
source install/setup.bash
```

## Run
**Option A: both nodes at once (launch file)**
```bash
ros2 launch gripper_listener pick_place.launch.py video_path:=/full/path/to/hand.mp4
```

**Option B: each node in its own terminal**
```bash
# terminal 1
ros2 run hand_detector hand_detector --ros-args -p video_path:=/full/path/to/hand.mp4
# terminal 2
ros2 run gripper_listener gripper_listener
```

Other input sources:
```bash
ros2 run hand_detector hand_detector --ros-args -p source:=webcam
ros2 run hand_detector hand_detector --ros-args -p source:=keyboard   # type o / c / n + Enter
```
Add `-p show_window:=true` to see the video with the detected hand drawn on it.

## Check the topic
```bash
ros2 topic list
ros2 topic echo /hand_state
rqt_graph
```

## How it was made
See [PROMPTS.md](PROMPTS.md) for the AI prompts used to build this project.
