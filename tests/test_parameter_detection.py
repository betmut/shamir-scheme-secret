import pytest
import modules.cheating_detection as cheat


#check parameter detection functioon 
@pytest.mark.parametrize(
        "coefficients, detection_parameter_value",
        [
            ([211, 1, 1, 2, 3], 222),
            ([23, 1, 1, 2, 3, 5, 8, 13], 60)
        ]
)
def test_parameter_detection(coefficients, detection_parameter_value):
    assert cheat._calculate_par_detection(coefficients) == detection_parameter_value
