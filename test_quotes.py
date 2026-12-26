import pytest
from click.testing import CliRunner
from unittest.mock import patch

from twarc.client2 import Twarc2
from twarc.command2 import quotes


@pytest.mark.parametrize(
    "flags, expected",
    [
        ([], None),
        (["--exclude-replies"], "replies"),
        (["--exclude-retweets"], "retweets"),
        (["--exclude-replies", "--exclude-retweets"], "retweets,replies"),
    ],
)
def test_quotes_exclusions(flags, expected):
    client = Twarc2(bearer_token="test")
    with patch.object(client, "get_paginated", return_value=[]) as request:
        result = CliRunner().invoke(quotes, [*flags, "123"], obj=client)

    assert result.exit_code == 0, result.output
    request.assert_called_once()
    params = request.call_args.kwargs["params"]
    if expected is None:
        assert "exclude" not in params
    else:
        assert params["exclude"] == expected
    assert "exclude_replies" not in params
    assert "exclude_retweets" not in params
