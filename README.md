# Math Exercise App

A simple math practice application built with **Python** and **Flet**.

This project was created as a personal learning project to practice Python programming and application development.

## Features

- Four mathematical operations:
  - Addition (+)
  - Subtraction (-)
  - Multiplication (*)
  - Division (/)
- Five difficulty levels.
- Randomly generated math problems.
- Automatic answer checking.
- Score tracking.
- High score tracking with local file storage.
- Android APK build workflow using GitHub Actions.

## Technologies

- **Python** 3.10+
- **Flet** 1.1.2
- **GitHub Actions** for Android APK builds

## Project Structure

```text
Math_game.0.1/
│
├── .github/
│   └── workflows/
│       └── build.yml
│
├── score/
│
├── main.py
├── math_base.py
├── pyproject.toml
├── LICENSE
└── README.md
```

## Installation and Running

### Requirements

- Python 3.10 or newer
- pip

### 1. Clone the repository

```bash
git clone https://github.com/JanSwino/Math_game.0.1.git
cd Math_game.0.1
```

### 2. Create a virtual environment

**Windows:**

```bash
python -m venv .venv
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install "flet==1.1.2"
```

### 4. Run the application

```bash
python main.py
```

## Android Build

The repository includes a GitHub Actions workflow for building an Android APK.

To start a build:

1. Open the **Actions** tab in the repository.
1.2. Select **Build Android APK**.
1.3. Click **Run workflow**.
1.4. After the build finishes, download the generated artifact from the workflow run. 
2. Also can just dowload the zip 
https://github.com/JanSwino/Math_game.0.1/releases/tag/v0.1.0

## Score System

The application tracks the current score and the highest score achieved.

The highest score is stored locally in a text file named `hight_score.txt`.

## License

This project is distributed under the MIT License. See the [LICENSE](LICENSE) file for details.

## Author

Created by [JanSwino](https://github.com/JanSwino).

This is a personal learning project. The application and its code may be improved and expanded over time.
