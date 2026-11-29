import pytest
from string_processor import StringProcessor


@pytest.mark.parametrize(
    "string, result",
    [
        ("hello my dear friend", "Hello my dear friend."),
        ("Hello my dear friend", "Hello my dear friend."),
        ("hello my dear friend.", "Hello my dear friend."),
        ("Hello my dear friend.", "Hello my dear friend."),
        ("a", "A."),
    ],
)
def test_process_positive(string, result):
    res = StringProcessor.process(string)
    assert res == result


@pytest.mark.parametrize(
    "string, result",
    [
        ("", "."),
        ("   ", "   ."),
        ("745", "745."),
    ],
)
def test_process_negative(string, result):
    res = StringProcessor.process(string)
    assert res == result


def test_process_negative_int():
    with pytest.raises(TypeError):
        StringProcessor.process(6743)


def test_process_negative_list():
    with pytest.raises(TypeError):
        StringProcessor.process(["hello", "world"])
