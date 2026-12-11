"""
hand_detector_node
------------------
Publishes the state of a hand on the topic /hand_state (std_msgs/Int32):

    0 = no hand visible
    1 = palm OPEN
    2 = palm CLOSED (fist)

Input sources (choose with the 'source' parameter):
    video     -> reads a video file (e.g. recorded on your phone)   [default]
    webcam    -> reads a live camera (device index 'camera_index')
    keyboard  -> no camera at all: type o / c / n + Enter in the terminal

Examples:
    ros2 run hand_detector hand_detector --ros-args -p video_path:=/home/saba/hand.mp4
    ros2 run hand_detector hand_detector --ros-args -p source:=keyboard
    ros2 run hand_detector hand_detector --ros-args -p source:=webcam
"""

import math
import sys
import threading

import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32

NO_HAND, OPEN, CLOSED = 0, 1, 2
LABELS = {NO_HAND: 'no hand', OPEN: 'OPEN', CLOSED: 'CLOSED'}

# MediaPipe hand landmark indices: fingertip and the joint below it (PIP)
FINGERS = [(8, 6), (12, 10), (16, 14), (20, 18)]  # index, middle, ring, pinky
WRIST = 0


def count_extended_fingers(landmarks):
    """A finger counts as extended if its tip is farther from the wrist than its middle joint.
    Using distances (not up/down) makes it work whatever way the hand is rotated."""
    w = landmarks[WRIST]

    def dist(p):
        return math.hypot(p.x - w.x, p.y - w.y)

    return sum(1 for tip, pip in FINGERS if dist(landmarks[tip]) > dist(landmarks[pip]))


class HandDetector(Node):
    def __init__(self):
        super().__init__('hand_detector')

        self.declare_parameter('source', 'video')
        self.declare_parameter('video_path', '')
        self.declare_parameter('camera_index', 0)
        self.declare_parameter('show_window', False)
        self.declare_parameter('rate_hz', 10.0)

        self.source = self.get_parameter('source').value
        self.show = self.get_parameter('show_window').value
        rate = self.get_parameter('rate_hz').value

        self.pub = self.create_publisher(Int32, 'hand_state', 10)
        self.state = NO_HAND
        self.last_logged = None

        if self.source == 'keyboard':
            self.get_logger().info('Keyboard mode: type  o = open,  c = closed,  n = no hand  (+ Enter)')
            threading.Thread(target=self._keyboard_loop, daemon=True).start()
        else:
            self._setup_camera()

        self.timer = self.create_timer(1.0 / rate, self._tick)

    # ---------- camera / video ----------
    def _setup_camera(self):
        import cv2
        import mediapipe as mp

        if not hasattr(mp, 'solutions'):
            self.get_logger().error(
                'This MediaPipe version has no mp.solutions. Install a compatible one:\n'
                '    pip3 install "mediapipe==0.10.14" "numpy<2"\n'
                'or run with -p source:=keyboard')
            raise SystemExit(1)

        self.cv2 = cv2
        if self.source == 'webcam':
            self.cap = cv2.VideoCapture(self.get_parameter('camera_index').value)
        else:
            path = self.get_parameter('video_path').value
            if not path:
                self.get_logger().error('No video_path given. Use: -p video_path:=/full/path/to/video.mp4')
                raise SystemExit(1)
            self.cap = cv2.VideoCapture(path)

        if not self.cap.isOpened():
            self.get_logger().error(f'Could not open {self.source}. Check the path / camera.')
            raise SystemExit(1)

        self.hands = mp.solutions.hands.Hands(
            static_image_mode=False, max_num_hands=1,
            min_detection_confidence=0.6, min_tracking_confidence=0.5)
        self.drawer = mp.solutions.drawing_utils
        self.hand_connections = mp.solutions.hands.HAND_CONNECTIONS
        self.get_logger().info(f'Reading from {self.source}. Publishing on /hand_state')

    def _read_frame_state(self):
        ok, frame = self.cap.read()
        if not ok and self.source == 'video':
            # end of video -> loop back to the start
            self.cap.set(self.cv2.CAP_PROP_POS_FRAMES, 0)
            ok, frame = self.cap.read()
        if not ok:
            return NO_HAND

        rgb = self.cv2.cvtColor(frame, self.cv2.COLOR_BGR2RGB)
        result = self.hands.process(rgb)

        state = NO_HAND
        if result.multi_hand_landmarks:
            lm = result.multi_hand_landmarks[0]
            extended = count_extended_fingers(lm.landmark)
            state = OPEN if extended >= 3 else CLOSED
            if self.show:
                self.drawer.draw_landmarks(frame, lm, self.hand_connections)

        if self.show:
            self.cv2.putText(frame, LABELS[state], (20, 40),
                             self.cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 2)
            self.cv2.imshow('hand_detector', frame)
            self.cv2.waitKey(1)
        return state

    # ---------- keyboard ----------
    def _keyboard_loop(self):
        keys = {'o': OPEN, 'c': CLOSED, 'n': NO_HAND}
        for line in sys.stdin:
            key = line.strip().lower()
            if key in keys:
                self.state = keys[key]

    # ---------- main loop ----------
    def _tick(self):
        if self.source != 'keyboard':
            self.state = self._read_frame_state()

        self.pub.publish(Int32(data=self.state))
        if self.state != self.last_logged:  # only print when it changes
            self.get_logger().info(f'Hand: {LABELS[self.state]}  -> published {self.state}')
            self.last_logged = self.state


def main(args=None):
    rclpy.init(args=args)
    node = HandDetector()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
