import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32MultiArray

# Plages attendues
TEMP_MIN = 15.0
TEMP_MAX = 35.0
HUM_MIN = 30.0
HUM_MAX = 70.0
PRES_MIN = 950.0
PRES_MAX = 1050.0

class SensorSubscriber(Node):
    def __init__(self):
        super().__init__('sensor_subscriber')
        self.subscription = self.create_subscription(
            Float32MultiArray,
            '/sensor_data',
            self.listener_callback,
            10)
        self.subscription  # pour éviter un warning "unused variable"
        self.get_logger().info('SensorSubscriber started, listening on /sensor_data')

    def listener_callback(self, msg: Float32MultiArray):
        try:
            t, h, p = msg.data[0], msg.data[1], msg.data[2]
        except Exception as e:
            self.get_logger().error('Received malformed message: ' + str(e))
            return

        ok_t = TEMP_MIN <= t <= TEMP_MAX
        ok_h = HUM_MIN <= h <= HUM_MAX
        ok_p = PRES_MIN <= p <= PRES_MAX

        if ok_t and ok_h and ok_p:
            self.get_logger().info(f'OK — T={t:.2f}C H={h:.2f}% P={p:.2f}hPa')
        else:
            problems = []
            if not ok_t:
                problems.append(f'T={t:.2f}C (attendu {TEMP_MIN}-{TEMP_MAX})')
            if not ok_h:
                problems.append(f'H={h:.2f}% (attendu {HUM_MIN}-{HUM_MAX})')
            if not ok_p:
                problems.append(f'P={p:.2f}hPa (attendu {PRES_MIN}-{PRES_MAX})')
            self.get_logger().warning('OUT OF RANGE: ' + '; '.join(problems))

def main(args=None):
    rclpy.init(args=args)
    node = SensorSubscriber()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
