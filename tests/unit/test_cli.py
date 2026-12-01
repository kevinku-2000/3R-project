"""Unit tests for CLI behavior."""

from unittest.mock import Mock

import pandas as pd
from click.testing import CliRunner

from three_r_project.scripts import three_r_project_script as cli_module


def test_cli_summary(tmp_path, monkeypatch):
    """Check CLI output using a simulated Excel reader."""
    path = tmp_path / "numbers.xlsx"
    path.touch()

    reader = Mock(return_value=pd.DataFrame([1, 2, 3, 4, 5]))
    monkeypatch.setattr(cli_module.pd, "read_excel", reader)

    result = CliRunner().invoke(
        cli_module.three_r_project_cli,
        ["--input", str(path)],
    )

    assert result.exit_code == 0, result.output
    assert "mean: 3.000000" in result.output
    assert "variance: 2.500000" in result.output
