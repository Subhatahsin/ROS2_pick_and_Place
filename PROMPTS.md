# Pick and Place Prompt

This project was built with help from Claude (Anthropic). These are the prompts I used, what came back, and what I changed.

## Prompt 1
> [screenshot of the task list] I want to build a hand gesture detection project using ros2. Explain the ROS2 environment and explain to me how can I build two packages in which the 1st one works as a detector and the second one reads the detector and prints an output.

**Result:** An explanation of ROS 2 nodes, topics and packages, and of each step of the task.

## Prompt 2
> i don't have a webcam. the task necessarily doesn't have to be with webcam. it can be pick and place based on a recorded video too. can you guide me step by step how can I complete this task. also I don't have ros2 installed yet, so first I need to solve that!

**Result:** Two Python packages (`hand_detector`, `gripper_listener`), a launch file, and step-by-step setup instructions. The detector reads a phone video instead of a webcam, and the listener turns open/closed hand into place/pick.

**What I had to fix / learned:**
- the ROS2 installation guidance from claude was now working for me and it was coming as an error in powershell. I reinstalled wsl from workshop 2.1 github guideline shat was shared from lee. After ubuntu was successfully installed, I run the required packages for mediapipe based on the commands given by claude and in between the errors lot of other prompts were given to claude to connect the both terminal untill the detector and the listener were reflecting a outcome from the given video. the source codefor the detector and listener was also working with keyboard comands for example, "c" for close and "o" for open. 

## Prompt 3
> How to upload the source code in the github public repository?

- instructions were given to upload the packages into the github repository.
