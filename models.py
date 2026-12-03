class Learner:
    def __init__(self, learner_id, name, programme, quiz_mark, registered_on):
        self.learner_id = learner_id
        self.name = name
        self.programme = programme
        self.__quiz_mark = None
        self.quiz_mark = quiz_mark
        self.registered_on = registered_on

    @property
    def quiz_mark(self):
        return self.__quiz_mark

    @quiz_mark.setter
    def quiz_mark(self, value):
        if not isinstance(value, int) or isinstance(value, bool):
            raise ValueError("Quiz mark must be a whole number.")

        if value < 0 or value > 100:
            raise ValueError("Quiz mark must be between 0 and 100.")

        self.__quiz_mark = value

    def calculate_fee(self):
        return 500.00

    def calculate_outcome(self):
        if self.quiz_mark >= 60:
            return "PASS"
        else:
            return "AT RISK"


class FundedLearner(Learner):
    def calculate_fee(self):
        return 250.00
