# AI Resume Screening System

A hybrid resume-job matching system that combines **TF-IDF similarity**, **semantic similarity**, and **skill overlap analysis** to score how well a resume matches a job description.

## Overview

This project is designed to:
- preprocess resume and job text,
- extract relevant skills,
- compute similarity scores,
- explain the matching decision, and
- run multi-job experiment evaluations.

## Features

- Resume-to-job matching engine
- Semantic similarity using transformer-based embeddings
- Skill overlap scoring
- Result analysis and experiment outputs
- CSV-based dataset handling

## Project Structure

- `src/` — core application and experiment scripts
- `data/` — datasets used by the project
- `outputs/` — generated experiment outputs
- `results/` — analysis and result files
- `requirements.txt` — Python dependencies

## Tech Stack

- Python
- Pandas
- Scikit-learn
- NLTK
- Sentence Transformers
- PyTorch
- Matplotlib / Seaborn

## Dataset Setup

Download the required datasets from Kaggle:

1. Resume Dataset: https://www.kaggle.com/datasets/snehaanbhawal/resume-dataset
2. Job Description Dataset: https://www.kaggle.com/datasets/ravindrasinghrana/job-description-dataset

After downloading:
- place the datasets inside the `data/` folder,
- ensure the file names match the paths used in the code.

## Installation

1. Clone the repository
2. Create and activate a virtual environment
3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Project

From the project root:

```bash
cd src
python run_multi_job.py
```

You can also run the main engine script from the `src` directory depending on your workflow.

## How to install

First download the datasets
1.Resume Dataset: https://www.kaggle.com/datasets/snehaanbhawal/resume-dataset
2.Job Description Dataset: https://www.kaggle.com/datasets/ravindrasinghrana/job-description-dataset

Then move this datasets to "Data" folder.
After that activate "virtual Environment" in the project folder.
Then download the dependencies from the requirements.txt file using the bash: pip install -r requirements.txt
Run the above mentioned file.

Nice You Are Done!!!!!!
