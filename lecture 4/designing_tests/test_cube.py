

import pytest
import cube



@pytest.mark.parametrize("x, expected", [(0, 0), (1, 1), (3, 27), (-3, -27),])
def test_cube(x, expected):
    assert cube.cube(x) == expected

