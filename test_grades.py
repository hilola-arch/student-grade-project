from grades import calculate_average, get_highest_grade, get_status, is_valid_grade


def test_calculate_average_empty():
    assert calculate_average([]) == 0


def test_calculate_average_single_and_multiple():
    assert calculate_average([80]) == 80
    assert calculate_average([60, 80, 100]) == 80


def test_get_highest_grade_empty():
    assert get_highest_grade([]) == 0


def test_get_highest_grade_values():
    assert get_highest_grade([45]) == 45
    assert get_highest_grade([50, 95, 72, 95]) == 95


def test_is_valid_grade_boundaries():
    assert is_valid_grade(0) is True
    assert is_valid_grade(100) is True
    assert is_valid_grade(55) is True


def test_is_valid_grade_out_of_range():
    assert is_valid_grade(-1) is False
    assert is_valid_grade(101) is False


def test_is_valid_grade_non_int_and_bool():
    assert is_valid_grade(True) is False
    assert is_valid_grade(False) is False
    assert is_valid_grade(85.5) is False
    assert is_valid_grade("90") is False


def test_get_status_passing_boundary():
    assert get_status(60) == "Passed"
    assert get_status(100) == "Passed"


def test_get_status_failing_boundary():
    assert get_status(59) == "Failed"
    assert get_status(0) == "Failed"


def test_combined_workflow_helpers():
    raw = [0, 59, 60, 100, True, -5, 120]
    valid = [g for g in raw if is_valid_grade(g)]
    assert valid == [0, 59, 60, 100]
    assert calculate_average(valid) == 54.75
    assert get_highest_grade(valid) == 100