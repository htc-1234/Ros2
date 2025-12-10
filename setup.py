import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'simple_py_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    
    data_files=[
        # 1. Kaynak Dizin Marker'ı (Hatanın kaynağıydı, şimdi bu yola ihtiyacımız var.)
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
            
        # 2. package.xml
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='kubra',
    maintainer_email='kubra@todo.todo',
    description='simple_py_pkg package',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            # DÜZELTME: '.py' uzantısı silindi. Modül yolu artık doğru.
            "television_node = simple_py_pkg.television:main", 
            
            # Diğer Komutlar
            "py_node = simple_py_pkg.simple_py_node:main",
            "counter_node = simple_py_pkg.counter_node:main",
            "channel_node = simple_py_pkg.television.py:main",
            "remote_controller_node = simple_py_pkg.remote_controller:main"

        ],
    },
)
