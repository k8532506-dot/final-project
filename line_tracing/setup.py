from setuptools import find_packages, setup

package_name = 'line_tracing'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='vv',
    maintainer_email='k8532506@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
        'line = line_tracing.line:main',
        'arduino_bridge = line_tracing.arduino_bridge:main',
        'line_detect = line_tracing.line_detect:main',
        'color_detect = line_tracing.color_detect:main',
        ],
    },
)
