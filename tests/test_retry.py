import logging

import pytest

from retry_wrapper.retry import (
    TransientError,
    PermanentError,
    call_with_retry,
)


class FakeServer:
    """A server that fails a specified number of times."""

    def __init__(self, fail_times=0, error=TransientError):
        self.fail_times = fail_times
        self.error = error
        self.calls = 0

    def __call__(self):
        self.calls += 1

        if self.calls <= self.fail_times:
            raise self.error(f"Request {self.calls} failed")

        return "Success"


def test_retry_recovers_with_backoff():

    waits = []
    server = FakeServer(fail_times=2)

    result = call_with_retry(
        server,
        attempts=4,
        base_delay=0.5,
        sleep=waits.append,
    )

    assert result == "Success"
    assert server.calls == 3
    assert waits == [0.5, 1.0]


def test_retry_stops_after_maximum_attempts():

    waits = []
    server = FakeServer(fail_times=99)

    with pytest.raises(TransientError, match="Request 4 failed"):
        call_with_retry(
            server,
            attempts=4,
            base_delay=0.5,
            sleep=waits.append,
        )

    assert server.calls == 4
    assert waits == [0.5, 1.0, 2.0]


def test_permanent_error_is_not_retried():

    waits = []
    server = FakeServer(
        fail_times=1,
        error=PermanentError,
    )

    with pytest.raises(PermanentError):
        call_with_retry(
            server,
            sleep=waits.append,
        )

    assert server.calls == 1
    assert waits == []


def test_unexpected_error_is_not_retried():

    server = FakeServer(
        fail_times=1,
        error=KeyError,
    )

    with pytest.raises(KeyError):
        call_with_retry(
            server,
            sleep=lambda seconds: None,
        )

    assert server.calls == 1


def test_retry_logs_each_failure(caplog):

    server = FakeServer(fail_times=2)

    caplog.set_level(logging.WARNING)

    call_with_retry(
        server,
        base_delay=0.5,
        sleep=lambda seconds: None,
    )

    messages = [
        record.getMessage()
        for record in caplog.records
    ]

    assert len(messages) == 2

    assert messages[0] == (
        "Attempt 1 failed: Request 1 failed; retrying in 0.5s"
    )

    assert messages[1] == (
        "Attempt 2 failed: Request 2 failed; retrying in 1.0s"
    )