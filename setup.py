from setuptools import find_packages, setup

setup(
    name='netbox-osp',
    version='0.1',
    description='A NetBox plugin for OSP management',
    install_requires=[],
    packages=find_packages(),
    include_package_data=True,
    zip_safe=False,
    python_requires='>=3.10',
)
