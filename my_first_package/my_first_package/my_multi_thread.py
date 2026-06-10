import rclpy as rp
from rclpy.executors import MultiThreadedExecutor

from rclpy.node import Node

from my_first_package.my_publisher import Publisher
from my_first_package.my_subscriber import Subscriber


def main():
    rp.init()
    pub = Publisher()
    sub = Subscriber()


    executor = MultiThreadedExecutor()
    executor.add_node(pub)
    executor.add_node(sub)
    
    try:
        executor.spin()
    finally:
        executor.shutdown()
        pub.destroy_node()
        sub.destroy_node()
        rp.shutdown()
    

if __name__ == '__main__':
    main()