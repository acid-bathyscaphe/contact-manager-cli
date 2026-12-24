import logging

from contactmanagercli.decorators.tools import measure_time


def test_measure_time_returns_original_result(caplog):
    @measure_time
    def calculate(value):
        return value * 2

    with caplog.at_level(logging.DEBUG, logger="contactmanagercli"):
        result = calculate(5)

    assert result == 10
    assert "Функция test_measure_time_returns_original_result.<locals>.calculate выполнена за" in caplog.text


def test_measure_time_logs_even_when_function_raises(caplog):
    @measure_time
    def fail():
        raise ValueError("test error")

    with caplog.at_level(logging.DEBUG, logger="contactmanagercli"):
        try:
            fail()
        except ValueError:
            pass
        else:
            raise AssertionError("ValueError was not raised")

    assert "выполнена за" in caplog.text
