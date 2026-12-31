from setuptools import setup
package_name = 'learning_nodes'
setup(
    name=package_name, version='1.0.0',
    packages=[package_name],
    description='ROS 2 communication and mobile robot control exercises',
    maintainer='Peilin Yuan',
    maintainer_email='maintainer@example.invalid',
    license='UNLICENSED',
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    entry_points={'console_scripts': [
        'talker = learning_nodes.talker:main',
        'listener = learning_nodes.listener:main',
        'figure_eight = learning_nodes.figure_eight:main',
        'path_publisher = learning_nodes.path_publisher:main',
    ]},
)
