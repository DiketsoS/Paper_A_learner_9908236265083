from database import create_table, add_learner, get_all_learners

create_table()

sample_learner = {
    "learner_id": "L101",
    "name": "Amina Nkosi",
    "programme": "Python",
    "quiz_mark": 82,
    "learner_type": "Standard",
    "registered_on": "2026-10-01",
    "outcome": "PASS",
    "fee": 500.00,
    "follow_up_date": "2026-10-15"
}

try:
    add_learner(sample_learner)
    print("Learner saved successfully.")

except Exception as error:
    print("Database message:", error)

print("\nSaved learners:")

for learner in get_all_learners():
    print(learner)
