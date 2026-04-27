from setuptools import find_packages, setup

setup(
    name='water_quality_mlops',
    version='0.1.0',
    packages=find_packages(),
    install_requires=[
        'pandas',
        'numpy',
        'scikit-learn',
        'xgboost',
        'mlflow',
        'streamlit'
    ]
)
