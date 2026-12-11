# Pick and Place Prompt

This project was built with help from Claude (Anthropic). These are the prompts I used, what came back, and what I changed.

## Prompt 1
> [screenshot of the task list] I want to build a pick and place project using ros2. Explain the ROS2 environment and 

**Result:** An explanation of ROS 2 nodes, topics and packages, and of each step of the task.

## Prompt 2
> i don't have a webcam. the task necessarily have to be with web can. it can be pick and place too. can you guide me step by step how can I complete this project. also I don't know how to use github

**Result:** Two Python packages (`hand_detector`, `gripper_listener`), a launch file, and step-by-step setup and GitHub instructions. The detector reads a phone video instead of a webcam, and the listener turns open/closed hand into place/pick.

**What I had to fix / learned:**
- _(write here: errors you hit, what you changed, what you understood)_

## Prompt 3
> _(add the next prompts as you go)_
