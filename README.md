Project Overview

The Research Publication Management System (RPMS) is a web-based platform designed to help researchers, faculty, and academic institutions manage, track, and analyze research publications. It provides a centralized solution for storing publication details, performing CRUD operations, and visualizing research trends through interactive dashboards.

This project also integrates DevOps practices using Git for version control and GitHub for repository management, ensuring maintainability, collaboration, and reproducibility.

Features

Add Publications: Add new research publications with details like title, authors, journal/conference, year, indexing type, and status.

Update & Delete: Easily update or delete publication records.

Data Visualization: Interactive dashboards showing publication trends, author contributions, and indexing distribution.

Version Control: Git commands used for tracking changes.

GitHub Integration: Centralized repository for collaboration and code history.

Installation & Setup

Clone the Repository:

git clone https://github.com/YourUsername/ResearchPublicationManager.git
cd ResearchPublicationManager


Install Dependencies:

pip install -r requirements.txt


Run the Application:

streamlit run FrontEnd/app.py


Database Setup:

Execute database.sql in Oracle SQL to create tables and sample data.

Update database connection details in the backend script if required.

Usage

Launch the Streamlit application.

Navigate through forms to add, update, or delete publications.

Use dashboard sections to view publication statistics.

All changes are tracked via Git commits.

Git & GitHub Workflow

Initialize Repository: git init

Stage Changes: git add .

Commit Changes: git commit -m "Initial commit"

Connect to Remote: git remote add origin <GitHub URL>

Push Changes: git push origin main

This ensures a version-controlled, collaborative development workflow.
