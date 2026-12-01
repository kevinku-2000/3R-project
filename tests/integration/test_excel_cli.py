"""Integration tests for the Excel command."""

from click.testing import CliRunner
from openpyxl import Workbook

from three_r_project.scripts.three_r_project_script import three_r_project_cli


def test_excel_cli(tmp_path):
    """Read all five values, including the first row."""
    path = tmp_path / "numbers.xlsx"
    workbook = Workbook()
    sheet = workbook.active

    for value in [1, 2, 3, 4, 5]:
        sheet.append([value])

    workbook.save(path)
    workbook.close()

    result = CliRunner().invoke(three_r_project_cli, ["--input", str(path)])

    assert result.exit_code == 0, result.output
    assert "mean: 3.000000" in result.output
    assert "variance: 2.500000" in result.output
