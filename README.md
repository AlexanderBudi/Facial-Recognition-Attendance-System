Automated Facial Recognition Attendance System
An end-to-end computer vision pipeline designed to automate attendance tracking. This system captures video feeds, detects and verifies faces in real-time, and securely logs attendance records into dynamically generated daily CSV files.

The project has evolved from a baseline proof-of-concept into a highly automated, production-ready system that leverages data augmentation and performance optimization to handle complex real-world edge cases.

🚀 Version History & Evolution
Version 2.0 (Current)
- The current iteration completely overhauls the recognition pipeline to maximize accuracy, automation, and real-time performance.

- Streamlined Data Ingestion: Leverages the Python os and glob modules to automatically parse and load reference photos from the Photos_Augmented directory into the system's database, completely automating the data ingestion process and eliminating manual file-by-file entry.

- Performance Optimization: Dynamically downscales video frames to 25% of their original size (fx=0.25, fy=0.25) before processing. This significantly reduces computational load, ensuring the system runs smoothly in real-time without frame lag.

- Strict Confidence Baseline: Replaced default boolean matching with a custom distance-based algorithm. The system calculates a precise match_percentage and enforces a strict 60.0% baseline similarity threshold to drastically reduce false positives.

- Anti-Duplication Logging: Implemented an active queue system that removes an individual from the tracker (employees.remove(name)) immediately after their first successful verification, preventing duplicate entries and CSV spam if someone remains in the camera frame.

- Automated Daily Reporting: Automatically generates and formats a new CSV log file timestamped with the current date, appending the precise hour, minute, and second of each employee's arrival.

Version 1.0 (Initial Prototype)
- The foundational build of the system.

- Successfully implemented face detection and basic matching against a static, manually curated dataset of images.

- Served as the proof-of-concept for the core architecture before identifying the need for better edge-case handling and processing efficiency.

🗂️ Project Structure
Plaintext
├── main.py                  # The core attendance tracking application
├── Photos_Augmented/        # Directory containing augmented/synthetic reference faces
├── [YYYY-MM-DD].csv         # Auto-generated daily attendance logs
├── requirements.txt         # Project dependencies
└── README.md                # Project documentation
🛠️ Technologies & Libraries Used
Language: Python

Computer Vision: OpenCV (cv2) for video capture and frame manipulation, face_recognition for generating facial encodings.

Data & Math: numpy for array manipulation and distance calculations.

System Operations: os, csv, and datetime for file system management and dynamic data logging.

⚙️ Setup and Installation
1. Clone the repository

Bash
git clone https://github.com/AlexanderBudi/Facial-Recognition-Attendance-System.git
cd Facial-Recognition-Attendance-System
2. Install dependencies
Ensure you have Python installed, then run:

Bash
pip install opencv-python numpy face_recognition
3. Load Reference Data
Ensure all reference images (.jpg, .jpeg, .png) are placed inside the Photos_Augmented folder. The system will automatically encode these upon startup.

💻 Usage
To start the automated attendance tracking pipeline:

Open your terminal in the project's root directory.

Run the main execution script:

Bash
python main.py
The system will initialize the camera, encode the database, and begin scanning. Once a face surpasses the 60% similarity threshold, their name and arrival time will be written to today's CSV log.

Press q to safely terminate the video feed and close the application.
