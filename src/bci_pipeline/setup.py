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
    description='EEG BCI to UR3 pipeline: PhysioNet EEGMMIDB decoder, jitter filter, command mapper, '
                'trained jitter reducer + learned jitter mitigator (real decoder jitter, no injection)',
    license='MIT',
    entry_points={
        'console_scripts': [
            'command_mapper = bci_pipeline.command_mapper:main',
            'jitter_filter = bci_pipeline.jitter_filter:main',
            'eeg_decoder = bci_pipeline.eeg_decoder:main',
            'download_data = bci_pipeline.download_data:main',
            'train_decoder = bci_pipeline.train_decoder:main',
            'jitter_reducer = bci_pipeline.jitter_reducer:main',
            'train_reducer = bci_pipeline.train_reducer:main',
            'fold_decoders = bci_pipeline.fold_decoders:main',
            'sim_logger = bci_pipeline.sim_logger:main',
            'home_arm = bci_pipeline.home_arm:main',
            'sim_twin = bci_pipeline.sim_twin:main',
            'train_mitigator = bci_pipeline.train_mitigator:main',
            'jitter_mitigator = bci_pipeline.jitter_mitigator:main',
            'evaluate_sim = bci_pipeline.evaluate_sim:main',
            'compare_stages = bci_pipeline.compare_stages:main',
            'summarize_subjects = bci_pipeline.summarize_subjects:main',
        ],
    },
)
