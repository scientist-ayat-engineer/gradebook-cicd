from gradebook.cli import main


def test_cli_prints_report(capsys):
    code = main(["--name", "Ayesha", "90", "95", "100"])
    out = capsys.readouterr().out
    assert code == 0
    assert "Report for Ayesha" in out
    assert "Average  : 95.0" in out
    assert "Grade    : A" in out
    assert "Result   : PASS" in out


def test_cli_fail_result(capsys):
    assert main(["30", "40"]) == 0
    out = capsys.readouterr().out
    assert "Grade    : F" in out
    assert "Result   : FAIL" in out


def test_cli_rejects_invalid_score(capsys):
    assert main(["150"]) == 1
    assert "Error:" in capsys.readouterr().out
