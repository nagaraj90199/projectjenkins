import pytest
from loan import loan_eligibility


def test_loan_approved():
    expected_output = (
        "Applicant Name: Nagaraj\n"
        "Loan Status: Loan Approved\n"
    )
    assert loan_eligibility("Nagaraj", 23, 20000, 760) == expected_output


def test_loan_under_review():
    expected_output = (
        "Applicant Name: Ravi\n"
        "Loan Status: Loan Under Review\n"
    )
    assert loan_eligibility("Ravi", 25, 18000, 680) == expected_output


def test_loan_rejected_age_income():
    expected_output = (
        "Applicant Name: Arun\n"
        "Loan Status: Rejected (Age or Income criteria not met)\n"
    )
    assert loan_eligibility("Arun", 19, 12000, 800) == expected_output
