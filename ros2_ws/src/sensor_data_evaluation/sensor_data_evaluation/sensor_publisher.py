import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32MultiArray
import random

class SensorPublisher(Node):
    def __init__(self):
        super().__init__('sensor_publisher')
        self.publisher_ = self.create_publisher(Float32MultiArray, '/sensor_data', 10)
        timer_period = 0.5  # secondes (2 Hz)
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.get_logger().info('SensorPublisher started, publishing every 0.5s')

    def timer_callback(self):
        # Génération aléatoire des données
        temperature = random.uniform(15.0, 35.0)
        humidity = random.uniform(30.0, 70.0)
        pressure = random.uniform(950.0, 1050.0)

        msg = Float32MultiArray()
        msg.data = [float(temperature), float(humidity), float(pressure)]

        self.publisher_.publish(msg)
        self.get_logger().info(f'Published: T={temperature:.2f}C, H={humidity:.2f}%, P={pressure:.2f}hPa')

def main(args=None):
    rclpy.init(args=args)
    node = SensorPublisher()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
