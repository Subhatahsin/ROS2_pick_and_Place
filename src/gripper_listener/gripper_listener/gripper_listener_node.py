"""
gripper_listener_node
---------------------
Subscribes to /hand_state (std_msgs/Int32) and acts like a simple robot gripper:

    hand CLOSES  -> gripper closes -> PICK
    hand OPENS   -> gripper opens  -> PLACE

It counts completed pick-and-place cycles.
"""

import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32

NO_HAND, OPEN, CLOSED = 0, 1, 2


class GripperListener(Node):
    def __init__(self):
        super().__init__('gripper_listener')
        self.sub = self.create_subscription(Int32, 'hand_state', self._on_hand_state, 10)
        self.holding = False
        self.cycles = 0
        self.get_logger().info('Gripper ready. Waiting for /hand_state ...')

    def _on_hand_state(self, msg):
        state = msg.data

        if state == CLOSED and not self.holding:
            self.holding = True
            self.get_logger().info('Hand closed -> gripper CLOSES -> PICK object')

        elif state == OPEN and self.holding:
            self.holding = False
            self.cycles += 1
            self.get_logger().info(
                f'Hand open -> gripper OPENS -> PLACE object  (pick-and-place #{self.cycles} done)')

        elif state == NO_HAND and self.holding:
            self.get_logger().warn('Hand lost while holding an object - gripper stays closed')


def main(args=None):
    rclpy.init(args=args)
    node = GripperListener()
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
