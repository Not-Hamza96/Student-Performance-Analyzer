📊 Student Result Analyzer (CSV-Based)

A Python program that reads student marks from a CSV file, analyzes academic performance, and generates rankings, grade distributions, subject toppers, and detailed reports — with an option to export results as JSON.

Built using NumPy, CSV handling, and Object-Oriented Programming.

🚀 Features:

📥 Load data from CSV files

📈 Calculate:

Student averages
Subject-wise averages
Class ranking
Weakest subject
Fail counts per student
🏆 Rank students automatically
📊 Grade distribution per subject
🥇 Subject toppers
🧾 Individual student reports
💾 Export results to results.json
🖥️ Command-line interface for easy use

📂 Project Structure
`student-result-analyzer/
│
├── main.py
├── sample_data.csv
├── results.json
├── README.md
└── requirements.txt`

📄 Sample CSV Format

The program expects the CSV file in this format:

hamza,harry,john,jack
English Language,English Literature,Science,History,Computer
34,45,75,87,98
23,76,90,87,34
12,65,86,89,70
26,78,65,99,55


Row 1 → Student names
Row 2 → Subject names
Remaining rows → Marks

⚙️ Installation & Setup
1️⃣ Clone the repository
git clone https://github.com/your-username/student-result-analyzer.git
cd student-result-analyzer

2️⃣ Install dependencies
pip install -r requirements.txt

3️⃣ Run the program
python main.py

🧑‍💻 How It Works

After running, choose from the menu:

1. Get Ranking
2. Get Summary
3. Get Grade Distribution
4. Get Report Of Each Student
5. Export Results
6. Get Subject Toppers
7. Exit

📤 Output
Rankings and reports appear in the terminal.
Exported data is saved in:
results.json

🛠 Technologies Used

Python 3
NumPy
CSV module
JSON
Object-Oriented Programming (OOP)

👨‍🎓 Author
Hamza

