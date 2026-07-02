# 🚀 Portfolio Bootstrapper

A Python application that automatically scaffolds professional Data Analytics and Data Science portfolio projects with a consistent structure, documentation, and essential project files.

---

## 📖 Overview

Portfolio Bootstrapper was created to eliminate repetitive project setup and enforce a consistent structure across all portfolio projects.

Instead of manually creating folders, README files, requirements, and licenses for every new project, this application generates a complete, organized project workspace in seconds.

The goal is to let data professionals spend less time on setup and more time solving business problems.

---

## ✨ Features

* 📁 Generates a standardized project folder structure
* 📄 Creates professional `README.md` files
* 📦 Generates `requirements.txt`
* 🚫 Generates a Python `.gitignore`
* 📜 Generates an MIT `LICENSE`
* 🧩 Template-driven file generation
* ⚙️ Centralized configuration
* 🎨 Rich console output
* 🧱 Modular architecture following software engineering best practices

---

## 🏗️ Project Structure

```text
portfolio-bootstrapper/
│
├── bootstrap.py
├── config.py
├── requirements.txt
├── README.md
├── LICENSE
│
├── core/
│   ├── folders.py
│   ├── readme.py
│   ├── requirements.py
│   ├── gitignore.py
│   ├── license.py
│   ├── logger.py
│   └── template_engine.py
│
├── templates/
│   ├── readme/
│   ├── requirements/
│   ├── gitignore/
│   └── license/
│
└── logs/
```

---

## 🚀 Getting Started

### Clone the repository

```bash
git clone <repository-url>
cd portfolio-bootstrapper
```

### Create a virtual environment

```bash
python -m venv .venv
```

### Activate the environment

**Windows PowerShell**

```powershell
.venv\Scripts\Activate.ps1
```

**Git Bash**

```bash
source .venv/Scripts/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the application

```bash
python bootstrap.py
```

---

## 📂 Generated Portfolio Structure

Each project is automatically created with the following layout:

```text
Project/
│
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
├── src/
├── dashboard/
├── models/
├── reports/
└── images/
```

---

## 🛠️ Technologies Used

* Python 3.13
* pathlib
* Rich
* Git
* GitHub
* Visual Studio Code

---

## 📌 Roadmap

### Version 1.0

* Folder generator
* README generator
* Requirements generator
* `.gitignore` generator
* MIT License generator
* Template engine
* Rich logging
* Error handling

Future enhancements may be explored as needed, but Version 1.0 is considered feature complete for its intended purpose.

---

## 👤 Author

**Malik Alfred Lasisi**

Data Analyst | Data Scientist | Python Developer

---

## 📄 License

This project is licensed under the MIT License.
