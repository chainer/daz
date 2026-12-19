import sys

import pytest

import daz


@pytest.mark.parametrize('enable', [daz.set_daz, daz.set_ftz])
@pytest.mark.parametrize('disable', [daz.unset_daz, daz.unset_ftz])
def test_shared_control(enable, disable):
    normal = sys.float_info.min
    subnormal = normal / 2

    enable()
    assert subnormal * 2 == 0
    result = normal / 2

    disable()
    assert result == 0
    assert subnormal * 2 == normal
    assert normal / 2 == subnormal
