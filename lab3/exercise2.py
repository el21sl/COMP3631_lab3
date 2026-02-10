import threading
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from rclpy.exceptions import ROSInterruptException
import signal
import math


class Exercise2(Node):
    def __init__(self):
        super().__init__('exercise2')
        self.publisher = self.create_publisher(Twist, '/cmd_vel', 10)
        self.rate = self.create_rate(10)  # 10 Hz

    def walk_forward(self):
        desired_velocity = Twist()
        desired_velocity.linear.x = 0.2  # Forward with 0.2 m/s
        for _ in range(40):  # Stop for a brief moment
            self.publisher.publish(desired_velocity)
            self.rate.sleep()
            
    def turn_90_ccw(self):
        desired_velocity = Twist()
        desired_velocity.angular.z = math.pi/2
        for _ in range(10):
            self.publisher.publish(desired_velocity)
            self.rate.sleep()

    def stop(self):
        desired_velocity = Twist()
        desired_velocity.linear.x = 0.0  # Send zero velocity to stop the robot
        self.publisher.publish(desired_velocity)

def main():
    def signal_handler(sig, frame):
        exercise_2.stop()
        rclpy.shutdown()

    rclpy.init(args=None)
    exercise_2 = Exercise2()

    signal.signal(signal.SIGINT, signal_handler)
    thread = threading.Thread(target=rclpy.spin, args=(exercise_2,), daemon=True)
    thread.start()

    try:
        while rclpy.ok():
            exercise_2.walk_forward()
            exercise_2.turn_90_ccw()
    except ROSInterruptException:
        pass


if __name__ == "__main__":
    main()


