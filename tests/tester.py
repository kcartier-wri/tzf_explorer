import pytest
from tzf_explorer.tz_utils import get_tzname


def test_tzf():
    tzn = get_tzname(46, -121)
    assert tzn == "America/Los_Angeles"