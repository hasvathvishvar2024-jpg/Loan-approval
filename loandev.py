class LoanResult:
    def __init__(self):
        self.debt_to_income_ratio = 0.0
        self.eligible_loan_amount = 0.0
        self.interest_rate = 0.0
        self.emi = 0.0
        self.status = "APPROVED"
    def __str__(self):
        return (
            f"--- Loan Decision Report ---\n"
            f"Debt-to-Income Ratio : {self.debt_to_income_ratio * 100:.2f}%\n"
            f"Eligible Loan Amount : ${self.eligible_loan_amount:.2f}\n"
            f"Interest Rate        : {self.interest_rate:.2f}%\n"
            f"Monthly EMI          : ${self.emi:.2f}\n"
            f"Final Status         : {self.status}\n"
            f"----------------------------"
        )
def process_loan(customer_id, age, monthly_salary, existing_loan_amount, 
                 credit_score, employment_type, requested_loan_amount, loan_tenure_months):
    if not customer_id or not str(customer_id).strip():
        raise ValueError("Customer ID cannot be empty.")
    if monthly_salary <= 0:
        raise ValueError("Monthly salary must be greater than zero.")
    if any(x < 0 for x in [age, credit_score, existing_loan_amount, requested_loan_amount, loan_tenure_months]):
        raise ValueError("Values cannot be negative.")
    if loan_tenure_months == 0:
        raise ValueError("Loan tenure must be at least 1 month.")
    normalized_emp = str(employment_type).strip().lower()
    if normalized_emp not in ["salaried", "self-employed"]:
        raise ValueError("Invalid employment type. Must be 'Salaried' or 'Self-Employed'.")
    result = LoanResult()
    if age < 18 or age > 65:
        result.status = "REJECTED (Age outside acceptable boundaries 18-65)"
        return result
    if credit_score < 500:
        result.status = "REJECTED (Poor Credit Score)"
        return result

 
    estimated_monthly_debt_payment = existing_loan_amount * 0.05
    result.debt_to_income_ratio = estimated_monthly_debt_payment / monthly_salary

  
    if result.debt_to_income_ratio > 0.45:
        result.status = "REJECTED (High Debt-to-Income Ratio)"
        return result

 
    if credit_score >= 750:
        base_rate = 7.5
    elif credit_score >= 650:
        base_rate = 9.5
    else:
        base_rate = 11.0

    
    if normalized_emp == "self-employed":
        base_rate += 0.5
    result.interest_rate = base_rate


    multiplier = 10.0 if normalized_emp == "salaried" else 8.0
    max_allowed_by_income = monthly_salary * multiplier
    result.eligible_loan_amount = max(0.0, max_allowed_by_income - existing_loan_amount)

  
    if requested_loan_amount > result.eligible_loan_amount:
        result.status = "REJECTED (Requested loan exceeds maximum eligible limit)"
        return result

   
    monthly_rate = (result.interest_rate / 100) / 12
    result.emi = (requested_loan_amount * monthly_rate * ((1 + monthly_rate) ** loan_tenure_months)) / \
                 (((1 + monthly_rate) ** loan_tenure_months) - 1)

    return result


if __name__ == "__main__":
    print("Running a local test loan application instance...")
    sample_report = process_loan("CUST-101", 30, 6000.0, 5000.0, 780, "Salaried", 25000.0, 36)
    print(sample_report)
