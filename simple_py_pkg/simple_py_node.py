#!/usr/bin/env python3

#library
import rclpy
from rclpy.node import Node
#method
def main(args=None):
    rclpy.init(args=None)
    node=Node("py_node")

    node.get_logger().info("Hello")

    rclpy.spin(node)
    rclpy.shutdown()
#"if_name_"block
if __name__=="__main__":
    main()