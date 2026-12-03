# Paper_A_learner_9908236265083
Project Overview
Learner Success Desk is an offline desktop application for managing learner records, quiz results, fees and follow-up dates. It also includes a number-guessing game.

Processing Workflow
Input: Read learner information from a CSV file and accept data through the Tkinter interface.
Validation: Check learner IDs, names, programmes, quiz marks, learner types and registration dates.
Calculations: Calculate PASS or AT RISK outcomes, learner fees and follow-up dates.
Storage: Save and manage learner records using an SQLite database.
Output: Display learner records, generate a text report and provide a number-guessing game.

Business Rules
Quiz marks must be whole numbers from 0 to 100.
A mark of 60 or higher results in PASS.
A mark below 60 results in AT RISK.
Standard learners pay R500.00.
Funded learners pay R250.00.
Follow-up dates fall 14 days after registration.

Foreseeable Errors
Invalid quiz mark: The CSV contains text instead of a valid whole number. The application will reject the row and explain the reason.
Invalid registration date: The date does not follow YYYY-MM-DD. The application will reject the row.
Duplicate learner ID: The database will prevent duplicate learner records.
Missing CSV file: The application will display an error message instead of crashing.

Offline Operation
The application uses Python, Tkinter and SQLite. It does not require an internet connection. The proposed REST API functions will remain separate and will not run during the assessment.