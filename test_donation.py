from donation import check_eligibility
def test_eligible():
    assert check_eligibility(25) == "Eligible"
def test_under_age():
    assert check_eligibility(17) == "Not Eligible"
def test_low_weight():
    assert check_eligibility(55) == "Not Eligible"
def test_over_age():
    assert check_eligibility(20) == "Not Eligible"