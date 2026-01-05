def loan_eligibility(name, age, income, credit_score):
    if age < 21 or income < 15000:
        status = "Rejected (Age or Income criteria not met)"
    else:
        if credit_score >= 750:
            status = "Loan Approved"
        elif credit_score >= 650:
            status = "Loan Under Review"
        else:
            status = "Loan Rejected"

    result = (
        f"Applicant Name: {name}\n"
        f"Loan Status: {status}\n"
    )
    return result


if __name__ == "__main__":
    name = "Nagaraj"
    age = 23
    income = 20000
    credit_score = 760

    print(loan_eligibility(name, age, income, credit_score))
