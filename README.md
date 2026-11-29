# Hours Studied Tracker

A lightweight web application built to help college students track, manage, and analyze their study hours across different courses to optimize productivity.

## The Problem

College students often struggle to gauge how much time they are actually dedicating to each of their courses, leading to poor time management and last-minute cramming. Without a centralized, distraction-free way to log study sessions and review past effort, it is difficult to build consistent study habits or balance workloads across multiple classes. This project aims to solve that by providing a simple, persistent study log and dashboard.

## How It Works

Hours Studied Tracker uses a client-server web architecture powered by a Python Flask backend and a local SQLite database. When a user accesses the web interface, Flask serves HTML templates styled with CSS and enhanced with JavaScript. Users can submit new study logs (including subject, duration, date, and notes), view their aggregated study totals on the main dashboard, and update or delete existing entries. All form submissions are processed through Flask routes, which execute SQL queries to persist and retrieve records in SQLite.

![System Architecture Diagram](System_Design.jpeg)

## Tech Stack

- **Language:** Python 3, HTML5, CSS3, JavaScript
- **Libraries & Frameworks:** Flask
- **Data Storage:** SQLite
- **External Tools:** Git / GitHub

## Setup & Installation (Fresh Terminal)
Follow these steps to run the application locally:

1. **Clone the repository and enter the directory:**
     git clone [https://github.com/ArshiyaCode01/hours-studied-tracker.git](https://github.com/ArshiyaCode01/hours-studied          tracker.git)
     cd hours-studied-tracker
2. **Create and activate a Python virtual environment:**
    python -m venv venv
    venv\Scripts\activate
3. **Install required dependancies:**
    pip install -r requirements.txt
4. **Run the application:**
     python3 app.py
5. **Open in Browser:**
     Navigate to http://127.0.0.1:5000 in your web browser.
