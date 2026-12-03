from models import Learner, FundedLearner

standard = Learner(
    "L101",
    "Amina Nkosi",
    "Python",
    82,
    "2026-10-01"
)

funded = FundedLearner(
    "L102",
    "Benjamin van Wyk",
    "Python",
    57,
    "2026-10-03"
)

print("Standard learner fee:", standard.calculate_fee())
print("Funded learner fee:", funded.calculate_fee())

print("Standard learner outcome:", standard.calculate_outcome())
print("Funded learner outcome:", funded.calculate_outcome())

# Test the validation setter
try:
    standard.quiz_mark = 150
except ValueError as error:
    print("Validation:", error)
