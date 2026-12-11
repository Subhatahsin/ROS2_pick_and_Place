from glob import glob
from setuptools import find_packages, setup

package_name = 'gripper_listener'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Saba',
    maintainer_email='saba@example.com',
    description='Subscribes to /hand_state and simulates a pick-and-place gripper',
    license='MIT',
    entry_points={
        'console_scripts': [
            'gripper_listener = gripper_listener.gripper_listener_node:main',
        ],
    },
)
