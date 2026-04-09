from setuptools import setup, find_packages

setup(
    name="zhuhana",
    version="0.1.3",
    packages=find_packages(),
    install_requires=["requests"],
    author="Zhuhana",
    author_email="admin@zhuhana.com",
    description="The client python SDK for the Zhuhana platform",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    license="MIT",
    include_package_data=True,
    package_data={
        "zhuhana": ["*.pyi", "py.typed"],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.7",
)
