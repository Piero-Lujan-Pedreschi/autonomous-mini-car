from setuptools import find_packages, setup

package_name = 'minicar_perception'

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
    maintainer='pierolp',
    maintainer_email='Pierolujanpedreschi10@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'scan_reader = minicar_bringup.scan_reader:main',
            'obstacle_detector = minicar_bringup.obstacle_detector:main',
        ],
    },
)
