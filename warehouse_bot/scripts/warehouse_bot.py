#!/usr/bin/env python3

from Search_2D import LPAstar
import rclpy
from rclpy.node import Node

class PlanPath(Node):  #Modify name
	def __init__(self):
		super().__init__("plan_path")    #Modify name

		

	def callback(self):
		pass



def main(args=None):
	rclpy.init(args=args)
	node=PlanPath()   #Modify name
	rclpy.spin(node)
	rclpy.shutdown()

if __name__=="__main__":
	main()