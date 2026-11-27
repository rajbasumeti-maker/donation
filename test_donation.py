from donation import check_eligibility
def test_eligible():
    assert check_eligibility(25, 55) == "Eligible"
def test_under_age():
    assert check_eligibility(17, 55) == "Not Eligible"
def test_low_weight():
    assert check_eligibility(30, 45) == "Not Eligible"
def test_over_age():
    assert check_eligibility(70, 60) == "Not Eligible"