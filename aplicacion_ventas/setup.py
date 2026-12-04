"""entrar a entorno virtual para utilizar la librería

cd .\.venv\
cd .\Scripts\
.\activate
pip install setuptools
cd .. (para salir de Scripts y venv)
"""
from setuptools import setup, find_packages
"""
formas más comunes de configurar un proyecto de python para su distribución/instalación setuptools 
es una biblioteca que extiende las funcionalidades de la biblioteca estándar de python setupscripts
tiene herramientas más avanzadas para la creación y todo lo relacionado con paquetes de python se utiliza 
para definir cómo se va a empaquetar y distribuir el código (incluyendo dependencias, metadatas, archivos, etc.)
"""
setup(
    name = 'aplicacion_ventas_pbar',
    version = '0.0.1.0',
    author = 'Paloma BArellano',
    author_email= 'yop@gmail.com',
    description= 'Paquete para gestionar ventas, precios, impuestos y descuentos',
    long_description=open('readme.md').read(),
    long_description_content_type='text/markdown',
    url='https://github.com/paloarella',
    package_dir={'aplicacion_ventas': '.'}, #indica que la raíz . es el directorio del paquete
    packages=['aplicacion_ventas'],
    install_requires = [],
    classifiers=[
    'Programming Language :: Python :: 3',
    'License :: OSI Approved :: MIT License',  # <- Debe llevar espacios y terminar en License
    'Operating System :: OS Independent'],
    python_requires = '>=3.7'
)

#pip install twine -> ayuda a distribuir paquetes de python en el repo oficial de python pypi
#pip list

#python setup.py sdist bdist_wheel
#https://pypi.org/account/register/
#API token
