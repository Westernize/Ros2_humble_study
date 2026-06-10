import rclpy as rp
from rclpy.node import Node
from turtlesim.msg import Pose 


class Subscriber(Node):
    def __init__(self):
        super().__init__('subscriber')
        self.subscription = self.create_subscription(
            Pose,
            'turtle1/pose',
            self.callback,
            10
        )
    def callback(self,msg):
        print("x:", msg.x, "y:", msg.y, "theta:", msg.theta)

    
def main():
    rp.init()
    node = Subscriber()
    rp.spin(node)
    node.destroy_node()
    rp.shutdown()


if __name__ == '__main__':
    main()