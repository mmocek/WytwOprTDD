from calculator.calc import ProgrammerCalculator


def test_environment_runs():
    calc = ProgrammerCalculator()
    assert calc is not None