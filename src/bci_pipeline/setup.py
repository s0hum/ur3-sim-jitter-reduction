from setuptools import find_packages, setup

package_name = 'bci_pipeline'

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
    maintainer='sohum',
    maintainer_email='sohum.p.gupta@gmail.com',
    description='EEG BCI to UR3 pipeline: fake/real EEG decoder, jitter filter, command mapper, '
                'jitter injector + trained jitter reducer',
    license='MIT',
    entry_points={
        'console_scripts': [
            'fake_decoder = bci_pipeline.fake_decoder:main',
            'command_mapper = bci_pipeline.command_mapper:main',
            'jitter_filter = bci_pipeline.jitter_filter:main',
            'eeg_decoder = bci_pipeline.eeg_decoder:main',
            'download_data = bci_pipeline.download_data:main',
            'train_decoder = bci_pipeline.train_decoder:main',
            'jitter_injector = bci_pipeline.jitter_injector:main',
            'jitter_reducer = bci_pipeline.jitter_reducer:main',
            'train_reducer = bci_pipeline.train_reducer:main',
        ],
    },
)
