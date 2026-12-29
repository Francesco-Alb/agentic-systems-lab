from agentic_systems_lab.smolagents.first_agent import calculate_square


def test_calculate_square() -> None:
    assert calculate_square(17) == 289
    assert calculate_square(-4) == 16
    assert calculate_square(0) == 0
