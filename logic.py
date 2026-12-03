# import modules
import csv
from datetime import date, timedelta
from array import array


# Fixed business rules stored in a tuple
RULES = (60, 14, 500.00, 250.00)

PASS_MARK = RULES[0]
FOLLOW_UP_DAYS = RULES[1]
STANDARD_FEE = RULES[2]
FUNDED_FEE = RULES[3]


def calculate_outcome(mark):
    if mark >= PASS_MARK:
        return "PASS"
    else:
        return "AT RISK"


def calculate_fee(learner_type):
    if learner_type == "Standard":
        return STANDARD_FEE
    elif learner_type == "Funded":
        return FUNDED_FEE
    else:
        raise ValueError("Learner type must be Standard or Funded.")


def calculate_follow_up(registration_date):
    return registration_date + timedelta(days=FOLLOW_UP_DAYS)


def validate_row(row):
    try:
        learner_id = row["learner_id"].strip()
        name = " ".join(row["name"].split())
        programme = row["programme"].strip()
        mark_text = row["quiz_mark"].strip()
        learner_type = row["learner_type"].strip().title()
        date_text = row["registered_on"].strip()

# Validation checks
        if not learner_id:
            raise ValueError("Learner ID is missing.")

        if not name:
            raise ValueError("Learner name is missing.")

        if not programme:
            raise ValueError("Programme is missing.")

        if not mark_text:
            raise ValueError("Quiz mark is missing.")

        mark = int(mark_text)

        if mark < 0 or mark > 100:
            raise ValueError("Quiz mark must be between 0 and 100.")

        if learner_type not in ("Standard", "Funded"):
            raise ValueError("Learner type must be Standard or Funded.")

        registration_date = date.fromisoformat(date_text)

        return {
            "learner_id": learner_id,
            "name": name,
            "programme": programme,
            "quiz_mark": mark,
            "learner_type": learner_type,
            "registered_on": registration_date.isoformat(),
            "outcome": calculate_outcome(mark),
            "fee": calculate_fee(learner_type),
            "follow_up_date": calculate_follow_up(
                registration_date
            ).isoformat()
        }

    except (ValueError, KeyError, AttributeError) as error:
        raise ValueError(str(error))


def load_learners(filename):
    accepted = []
    rejected = []

    with open(filename, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        reader.fieldnames = [heading.strip().lower() for heading in reader.fieldnames]
        print("CSV HEADERS:", reader.fieldnames)

        for row_number, row in enumerate(reader, start=2):
            try:
                learner = validate_row(row)
                accepted.append(learner)

            except ValueError as error:
                rejected.append({
                    "row": row_number,
                    "reason": str(error)
                })

    return accepted, rejected


def get_programmes(learners):
    
    return set(learner["programme"] for learner in learners)


def get_marks(learners):
    
    marks = array("i")

    for learner in learners:
        marks.append(learner["quiz_mark"])

    return marks


def search_learner(learners, learner_id):
    
    for learner in learners:
        if learner["learner_id"] == learner_id:
            return learner

    return None


def sort_learners(learners):
    """Return learners sorted by name."""
    return sorted(learners, key=lambda learner: learner["name"])


def calculate_summary(learners):
   
    pass_count = 0
    at_risk_count = 0
    total_fees = 0.0

    for learner in learners:
        if learner["outcome"] == "PASS":
            pass_count += 1
        elif learner["outcome"] == "AT RISK":
            at_risk_count += 1

        total_fees += learner["fee"]

    return {
        "accepted": len(learners),
        "pass": pass_count,
        "at_risk": at_risk_count,
        "total_fees": total_fees
    }

from logic import load_learners, calculate_summary, get_marks

accepted, rejected = load_learners("learners.csv")

print("Accepted records:", len(accepted))
print("Rejected records:", len(rejected))

print("\nLearner summary:")
print(calculate_summary(accepted))

print("\nQuiz marks:")
print(get_marks(accepted))

print("\nRejected records:")
for record in rejected:
    print(record)