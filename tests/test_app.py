# *****************************************************************************
# *                                                                           *
# *   IMPORTANT: DO NOT MODIFY THIS FILE                                      *
# *                                                                           *
# *   This testing file is provided to help you check the functionality of    *
# *   your code and understand the requirements for this assignment.          *
# *                                                                           *
# *   Please review the tests carefully to understand what is expected, but   *
# *   DO NOT make any changes to this file. Modifying this file will          *
# *   interfere with the grading system, lead to incorrect results, and       *
# *   will be flagged as cheating.                                            *
# *                                                                           *
# *   Focus on writing your own code to meet the requirements outlined in the *
# *   tests.                                                                  *
# *                                                                           *
# *****************************************************************************


from common_setup import pre_test_setup
from central_setup.central_setup import check_internet_connection

def test_all():
    # Call pre_test_setup and destructure the returned values
    test_outputs, test_points_awarded, test_feedback, test_response_data = pre_test_setup()
    if check_internet_connection():
        assert test_response_data['totalPointsAwarded'] == test_response_data['totalPointsPossible'], test_feedback
    else:
        # Check the terminal outputs for each test
        for test_name, output in test_outputs.items():
            assert "passed" in output.lower(), f"Test '{test_name}' failed with output: {output}"

if __name__ == "__main__":
    test_all()