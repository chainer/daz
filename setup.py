#!/usr/bin/env python
import os
import runpy

import setuptools


extras_require = {
    'stylecheck': [
        'hacking',
        'autopep8',
    ],
    'test': [
        'numpy',
        'pytest',
        'pytest-timeout',
    ],
}

here = os.path.abspath(os.path.dirname(__file__))
version_file = os.path.join(here, 'daz', '_version.py')
__version__ = runpy.run_path(version_file)['__version__']

setuptools.setup(
    name='daz',
    version=__version__,
    description=('daz: Denormals are zeros. '
                 'The tool to change the CPU flag about denormals number.'),
    author='Ryosuke Okuta',
    author_email='okuta@preferred.jp',
    url='https://github.com/chainer/daz',
    license='MIT License',
    packages=[
        'daz',
    ],
    package_data={"daz": ["py.typed", "daz.pyi"]},
    ext_modules=[setuptools.Extension('daz._core', ['daz/_core.c'])],
    zip_safe=False,
    extras_require=extras_require,
)
