Automated OMR Evaluation & Scoring System
👤 About Me

Hi! I am Rajkumar, from JRI Gandhigram Rural Institution, Tindakar.
I am currently pursuing 3rd year B.Sc. Computer Science and Applications (Final Year).

This project, Automated OMR Evaluation & Scoring System, is my solo work under the team name Black Nero. Although it’s not yet fully completed, I’ve given my best effort as a solo competitor. I am satisfied with the progress so far and I look forward to improving and enhancing this system further.

📌 Project Overview

Manual OMR sheet evaluation is time-consuming, error-prone, and resource-intensive, especially during placement readiness assessments where thousands of students participate.

This project is designed to build an automated OMR evaluation and scoring system that:

Reduces evaluation time from days to minutes.

Ensures high accuracy (<0.5% error tolerance).

Provides subject-wise and total scoring for each student.

Offers a web application interface for evaluators to upload, process, and manage results.

🚩 Problem Statement

At Innomatics Research Labs, placement readiness exams are conducted across multiple subjects. Each OMR sheet:

Has 100 questions (20 per subject across 5 subjects).

Needs manual checking, counting, and scoring by evaluators.

Challenges faced:

⏳ Delays in releasing results.

❌ Human errors during evaluation.

👥 High manpower required.

🔄 Slower feedback loops for students.

🎯 Objective

To design a scalable, automated OMR evaluation system that:

Works with OMR sheets captured via mobile phone camera.

Preprocesses and corrects distortions.

Detects and evaluates marked bubbles.

Matches responses with predefined answer keys.

Produces per-subject scores (0–20 each) and total scores (0–100).

Provides a web application dashboard for uploading, monitoring, exporting, and reviewing results.

⚙️ Workflow

Students fill OMR sheets during exams.

Sheets are digitized (captured via mobile).

Evaluator uploads files to the web application.

System automatically:

Detects sheet orientation.

Rectifies perspective distortion.

Identifies bubble grids & responses.

Classifies marked/unmarked bubbles.

Matches answers with the key.

Generates scores (subject-wise & total).

Results are stored in a database and available as CSV/Excel.

Evaluators access results & statistics via the dashboard.

💡 Proposed Solution

The Automated OMR Evaluation & Scoring System will include:

Capture: Upload scanned/captured OMR sheets.

Preprocessing: Correct rotation, skew, and perspective.

Bubble Detection: Use OpenCV and image processing techniques.

Answer Key Matching: Compare extracted answers with key.

Result Generation: Export structured results with transparency overlays.

Web Application: Evaluator-friendly interface to upload and monitor.

Storage: Keep audit logs, rectified images, and JSON results for review.

🛠️ Tech Stack
Core OMR Evaluation

Python – Main programming language

OpenCV – Image preprocessing, bubble detection

NumPy / SciPy – Array manipulation & thresholding

Scikit-learn / TensorFlow Lite (Optional) – For ambiguous mark classification

PyMuPDF / PDFPlumber – Handle scanned PDFs

Pillow – Image manipulation

Web Application

Flask / FastAPI – Backend APIs

Streamlit – Frontend dashboard (MVP)

SQLite / PostgreSQL – Database for results & audit trails

📊 Current Status

✅ Initial pipeline for preprocessing & bubble detection is being implemented.

🚧 Work in progress for full answer key integration & web interface.

💪 This is a solo project, still under development, but already functional at a prototype level.

🏆 Reflections

As a solo competitor, I am proud of what I’ve achieved so far.

This project has helped me explore Computer Vision, Python, and Web Development.

It is not fully complete yet, but I am confident of improving it step by step.

I am satisfied with my work at this stage, and I look forward to expanding and optimizing the system further.

👥 Team

Team Name: Black Nero

Solo Developer: Rajkumar

📌 If you are interested in collaborating, feel free to fork this repository or connect with me
