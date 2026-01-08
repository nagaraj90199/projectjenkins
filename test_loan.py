import pytest
from loan import loan_eligibility


def test_loan_approved():
    expected_output = (
        "Applicant Name: Nagaraj\n"
        "Loan Status: Loan Approved\n"
    )
    assert loan_eligibility("Nagaraj", 23, 20000, 760) == expected_output
