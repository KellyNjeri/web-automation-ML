# Automation & Predictive Modeling Project

## Overview
This repository contains two main components:  
1. **Selenium Login Test** – Automates the login process of a web application to verify valid credentials and successful login behavior.  
2. **Predictive Modeling** – A Jupyter Notebook performing a classification task on the Breast Cancer dataset using a Random Forest model.

## Features
- **Login Test**:
  - Automates form filling and submission
  - Validates login success via page messages
  - Can be extended to test invalid credentials or additional workflows
- **Predictive Model**:
  - Loads and preprocesses dataset
  - Encodes categorical features
  - Trains Random Forest classifier
  - Evaluates model using accuracy, F1-score, and classification report

## Prerequisites
- Python 3.x
- Selenium (`pip install selenium`)
- scikit-learn (`pip install scikit-learn`)
- pandas & numpy (`pip install pandas numpy`)
- WebDriver for browser (e.g., ChromeDriver)

## Usage

### Selenium Login Test
1. Update `login_test.py` with the target URL, username, and password.
2. Run:
   ```bash
   python login_test.py
