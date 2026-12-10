from main import main

def test_cli_ok(capsys):
    rc = main(["--kind", "sine", "--n", "10", "--window", "3", "--seed", "1"])
    out = capsys.readouterr().out
    assert rc == 0
    assert "Среднее арифметическое" in out

def test_cli_bad_window(capsys):
    rc = main(["--n", "5", "--window", "10"])
    err = capsys.readouterr().err
    assert rc == 1
    assert "Ошибка" in err