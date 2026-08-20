import sys
from loan_processing_system import process_loan
tests_passed = 0
tests_failed = 0
def check_and_record(test_name, condition):
    global tests_passed, tests_failed
    if condition:
        print(f"[PASS] {test_name}")
        tests_passed += 1
    else:
        print(f"[FAIL] {test_name}")
        tests_failed += 1
def test_minimum_age_boundary():
    minor = process_loan("Q-01", 17, 5000, 0, 700, "Salaried", 10000, 12)
    adult = process_loan("Q-02", 18, 5000, 0, 700, "Salaried", 10000, 12)
    check_and_record("Minimum Age Under 18 Rejected", "REJECTED" in minor.status)
    check_and_record("Minimum Age Exactly 18 Allowed", "Age" not in adult.status)
def test_maximum_age_boundary():
    old_reject = process_loan("Q-03", 66, 5000, 0, 700, "Salaried", 10000, 12)
    old_accept = process_loan("Q-04", 65, 5000, 0, 700, "Salaried", 10000, 12)
    check_and_record("Maximum Age Over 65 Rejected", "REJECTED" in old_reject.status)
    check_and_record("Maximum Age Exactly 65 Allowed", "Age" not in old_accept.status)
def test_invalid_salary():
    try:
        process_loan("Q-05", 30, 0, 0, 700, "Salaried", 10000, 12)
        check_and_record("Invalid Salary Zero Catch", False)
    except ValueError:
        check_and_record("Invalid Salary Zero Catch", True)
def test_poor_credit_score():
    poor_credit = process_loan("Q-06", 30, 5000, 0, 450, "Salaried", 10000, 12)
    check_and_record("Poor Credit Score Under 500 Rejected", "REJECTED" in poor_credit.status)
def test_high_debt_to_income_ratio():
    heavy_debt = process_loan("Q-07", 30, 3000, 50000, 700, "Salaried", 5000, 12)
    check_and_record("High Debt-to-Income Ratio Rejected", "REJECTED" in heavy_debt.status)
def test_different_employment_categories():
    salaried = process_loan("Q-08", 30, 10000, 0, 800, "Salaried", 10000, 12)
    self_emp = process_loan("Q-09", 30, 10000, 0, 800, "Self-Employed", 10000, 12)
    check_and_record("Self-Employed Interest Premium Verification", self_emp.interest_rate > salaried.interest_rate)
def test_boundary_loan_amounts():
    over_limit = process_loan("Q-10", 30, 2000, 0, 700, "Salaried", 999999, 12)
    check_and_record("Boundary Loan Amount Limit Exceeded Rejection", "REJECTED" in over_limit.status)
def test_emi_calculation_accuracy():
    calc_check = process_loan("Q-11", 30, 5000, 0, 800, "Salaried", 10000, 12)
    accurate = abs(calc_check.emi - 867.57) < 1.0
    check_and_record("EMI Calculation Math Accuracy Within Bounds", accurate)
def test_invalid_input_handling():
    try:
        process_loan("Q-12", 30, 5000, 0, 700, "Contractor", 10000, 12)
        check_and_record("Invalid Employment Text Handled Gracefully", False)
    except ValueError:
        check_and_record("Invalid Employment Text Handled Gracefully", True)
def test_exception_handling():
    try:
        process_loan("   ", 30, 5000, 0, 700, "Salaried", 10000, 12)
        check_and_record("Blank Customer ID Throws Custom Exception", False)
    except ValueError:
        check_and_record("Blank Customer ID Throws Custom Exception", True)
if __name__ == "__main__":
    print("==================================================")
    print("   STARTING LOAN PROCESSING AUTOMATED QA SUITE    ")
    print("==================================================\n")
    test_minimum_age_boundary()
    test_maximum_age_boundary()
    test_invalid_salary()
    test_poor_credit_score()
    test_high_debt_to_income_ratio()
    test_different_employment_categories()
    test_boundary_loan_amounts()
    test_emi_calculation_accuracy()
    test_invalid_input_handling()
    test_exception_handling()
    print("\n==================================================")
    print("               QA TEST SUMMARY                    ")
    print("==================================================")
    print(f"Total Tests Passed: {tests_passed}")
    print(f"Total Tests Failed: {tests_failed}")
    print("==================================================")
    if tests_failed > 0:
        sys.exit(1) # Stops Jenkins builds automatically if QA fails
