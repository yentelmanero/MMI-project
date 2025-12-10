from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'MMI_Project_Package'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Tobias Pellkvist',
    maintainer_email='e12024024@student.tuwien.ac.at',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'led = MMI_Project_Package.led_node:main',
            'handler = MMI_Project_Package.handler_node:main',
            'camera = MMI_Project_Package.camera_node:main',
            'motor = MMI_Project_Package.motor_node:main',
            'button = MMI_Project_Package.button_node:main',
        ],
    },
)
