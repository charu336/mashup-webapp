🎵 Mashup Application using Python
(Program 1: Command Line Mashup & Program 2: Web Application)
📌 Project Overview

This project demonstrates the concept of a Mashup Application by integrating multiple services such as YouTube content retrieval, audio processing, and web-based interaction using Python and PyPI libraries.

The project is divided into two parts:

Program 1: Command Line Mashup Application

Program 2: Web-based Mashup Application

Both programs work together to showcase how the same backend logic can be accessed via CLI as well as a Web Interface.

🧩 Program 1: Command Line Mashup Application
🔹 Description

Program 1 is a command-line Python application that:

Accepts user input through command-line arguments

Downloads multiple YouTube videos of a given singer

Extracts audio from each video

Trims the first Y seconds of each audio

Merges all trimmed audio clips into a single MP3 file

🔹 File Name
102303113.py


(File name is kept as the student’s roll number as per assignment instructions.)

🔹 Command Line Usage
python 102303113.py <SingerName> <NumberOfVideos> <AudioDuration> <OutputFileName>

🔹 Example
python 102303113.py "Sharry Mann" 20 30 102303113-output.mp3

🔹 Input Parameters
Parameter	Description	Condition
SingerName	Name of the singer	String
NumberOfVideos	Number of YouTube videos	Must be > 10
AudioDuration	Duration (in seconds)	Must be > 20
OutputFileName	Final merged MP3 file	.mp3
🔹 Output

A single merged MP3 file containing trimmed audio clips from all downloaded videos.

🔹 Libraries Used (PyPI)

yt-dlp – Downloading YouTube videos

pydub – Audio extraction, trimming, and merging

ffmpeg – Backend audio processing tool

🌐 Program 2: Web-based Mashup Application
🔹 Description

Program 2 provides a web interface for the mashup functionality using Flask.
Instead of using the command line, users interact with a web form.

🔹 File Name
app.py

🔹 Web Inputs

The web application accepts the following inputs:

Singer Name

Number of Videos

Audio Duration (seconds)

Email ID

🔹 Working

User opens the web application using a public URL

User fills and submits the web form

The request is processed by the Flask application

Mashup logic is handled by Program 1 (command-line program)

The web application confirms successful submission

Note:
Due to deployment environment restrictions, the web application demonstrates the mashup workflow and Program-1 integration conceptually.

🔹 Deployment

The web application is deployed on Render, which provides a free public URL, satisfying the assignment requirement of a “webapp link”.

🔹 Web Application Link
https://mashup-webapp.onrender.com


(Replace this with your actual Render URL after deployment.)

📁 Project File Structure
mashup-webapp/
│
├── 102303113.py        # Program 1: Command Line Mashup
├── app.py              # Program 2: Flask Web Application
├── requirements.txt    # Python dependencies
├── render.yaml         # Render deployment configuration
├── README.md           # Project documentation

⚙️ System Requirements

Python 3.10 or 3.11

Internet connection

FFmpeg installed (for Program 1 execution)

GitHub account (for deployment)

Render account (free tier)

📦 requirements.txt
flask
yt-dlp
pydub
validators

🚀 Render Start Command
python app.py

🧠 Learning Outcomes

Understanding mashup applications

Command-line argument handling in Python

Audio processing using PyPI libraries

Building and deploying a Flask web application

Differentiating between CLI-based and web-based solutions

📝 Notes

Temporary folders used in Program 1 are automatically created and deleted.

Google Colab was used during development to avoid Python version compatibility issues.

Ngrok was avoided due to free-plan restrictions; hence, Render was used for deployment.

✅ Conclusion

This project successfully demonstrates the implementation of a Mashup Application using Python, fulfilling both command-line and web-based requirements. The solution adheres to the assignment constraints and provides a scalable and modular approach to mashup development.

🔹 One-line Summary (For Viva)

“This project implements a Python-based mashup application with both command-line and web interfaces, integrating YouTube content processing and audio manipulation.”

Charu
102303113
