'''
The setup file is used to define the configuration of our project
'''


from setuptools import find_packages,setup
from typing import List


requirements_lst:List[str]=[]
def get_requirements()->List[str]:
    try:
        with open('requirements.txt','r') as file:
            lines=file.readlines()
            for line in lines:
                requirements=line.strip()
                if requirements and requirements!='-e .':
                    requirements_lst.append(requirements)
    except FileNotFoundError:
        print("requirements.txt file does not exist")

    return requirements_lst

print(get_requirements())

setup(
    name="NetworkSecurity",
    version="0.0.0.1",
    author="Shivam Pandey",
    author_email="shivampandey2442@gmail.com",
    packages=find_packages(),
    requires=get_requirements()
)

    