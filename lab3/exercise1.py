import threading
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from rclpy.exceptions import ROSInterruptException
import signal


class Exercise1(Node):
    def __init__(self):
        super().__init__('exercise1')
        self.publisher = self.create_publisher(Twist, '/cmd_vel', 10)
        self.rate = self.create_rate(10)  # 10 Hz

    def spin_cw(self):
        desired_velocity = Twist()
        # desired_velocity.linear.x = 0.2  # Forward with 0.2 m/s
        desired_velocity.angular.z = 0.2 # turn ccw with w = 0.2rad/s
        for _ in range(30):  # Stop for a brief moment
            self.publisher.publish(desired_velocity)
            # self.rate.sleep()

    def stop(self):
        desired_velocity = Twist()
        desired_velocity.linear.x = 0.0  # Send zero velocity to stop the robot
        self.publisher.publish(desired_velocity)

def main():
    def signal_handler(sig, frame):
        exercise_1.stop()
        rclpy.shutdown()

    rclpy.init(args=None)
    exercise_1 = Exercise1()

    signal.signal(signal.SIGINT, signal_handler)
    thread = threading.Thread(target=rclpy.spin, args=(exercise_1,), daemon=True)
    thread.start()

    try:
        while rclpy.ok():
            exercise_1.spin_cw()
    except ROSInterruptException:
        pass


if __name__ == "__main__":
    main()


