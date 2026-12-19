"""Run pytest with independent DAZ and FTZ controls on AArch64 Linux."""
import ctypes
import platform
import sys

import pytest


FPCR_AH = 1 << 1


def read_fpcr(libm):
    # On AArch64 glibc, femode_t is an unsigned int holding FPCR.
    mode = ctypes.c_uint()
    if libm.fegetmode(ctypes.byref(mode)):
        raise RuntimeError('Failed to read FPCR')
    return mode.value


def main():
    if sys.platform != 'linux' or platform.machine() != 'aarch64':
        raise RuntimeError('Expected AArch64 Linux')

    libm = ctypes.CDLL('libm.so.6')
    mode = ctypes.c_uint(read_fpcr(libm) | FPCR_AH)
    if libm.fesetmode(ctypes.byref(mode)) or read_fpcr(libm) != mode.value:
        raise RuntimeError('Cannot enable FPCR.AH. QEMU must support FEAT_AFP')

    print('FPCR.AH=1, testing independent DAZ and FTZ')
    status = pytest.main(['--controls=independent', *sys.argv[1:]])
    if read_fpcr(libm) != mode.value:
        raise RuntimeError('Tests did not preserve FPCR')
    return status


if __name__ == '__main__':
    sys.exit(main())
