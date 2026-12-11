from glob import glob
from setuptools import find_packages, setup

package_name = 'hand_detector'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),

    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Saba',
    maintainer_email='saba@example.com',
    description='Detects open/closed palm from a video, webcam or keyboard and publishes it on /hand_state',
    license='MIT',
    entry_points={
        'console_scripts': [
            'hand_detector = hand_detector.hand_detector_node:main',
        ],
    },
)
