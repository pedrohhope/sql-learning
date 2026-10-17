from scripts.progresso import LEVELS, level_for_points, render_bar


def test_level_for_points_returns_iniciante_at_zero():
    assert level_for_points(0) == (1, "Iniciante")


def test_level_for_points_returns_correct_level_at_threshold():
    assert level_for_points(250) == (3, "Padawan SQL")


def test_level_for_points_returns_correct_level_between_thresholds():
    assert level_for_points(300) == (3, "Padawan SQL")


def test_level_for_points_returns_top_level_above_max():
    assert level_for_points(9999) == (len(LEVELS), "Lenda do SQL")


def test_render_bar_all_done():
    assert render_bar(10, 10) == "█" * 10


def test_render_bar_none_done():
    assert render_bar(0, 10) == "·" * 10


def test_render_bar_half_done():
    assert render_bar(5, 10) == "█████·····"
