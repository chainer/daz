import platform

import pytest

import daz


collect_ignore = []


def pytest_addoption(parser):
    # CI supplies the expected behavior independently of the extension.
    arm64 = platform.machine().lower() in ('aarch64', 'arm64')
    parser.addoption('--controls', choices=('independent', 'shared'),
                     default='shared' if arm64 else 'independent',
                     help='Expected behavior of the DAZ and FTZ controls')


def pytest_configure(config):
    # Select one hardware contract while always running the common tests.
    if config.getoption('controls') == 'shared':
        collect_ignore[:] = ['test_daz.py']
    else:
        collect_ignore[:] = ['test_shared.py']


@pytest.fixture(autouse=True)
def reset_controls():
    daz.unset_daz()
    daz.unset_ftz()
    yield
    daz.unset_daz()
    daz.unset_ftz()
