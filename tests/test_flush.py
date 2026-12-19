import sys

import numpy as np
import pytest

import daz


def test_input_and_result_flushing():
    normal = sys.float_info.min
    subnormal = normal / 2
    daz.set_ftz()
    daz.set_daz()
    assert subnormal * 2 == 0
    result = normal / 2

    # DAZ affects comparisons. Check the stored result after disabling it.
    daz.unset_daz()
    daz.unset_ftz()
    assert result == 0
    assert subnormal * 2 == normal
    assert normal / 2 == subnormal


@pytest.mark.parametrize('dtype', [np.float32, np.float64])
def test_input_and_result_flushing_with_numpy(dtype):
    normal = np.full(3, np.finfo(dtype).tiny, dtype=dtype)
    subnormal = normal / 2
    daz.set_daz()
    daz.set_ftz()
    np.testing.assert_equal(subnormal * 2, 0)
    result = normal / 2

    daz.unset_ftz()
    daz.unset_daz()
    np.testing.assert_equal(result, 0)
    np.testing.assert_equal(subnormal * 2, normal)
    np.testing.assert_equal(normal / 2, subnormal)
