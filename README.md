AI Career Intelligence System

 An Explainable AI-Powered Resume Analysis, Job Matching, and Skill Gap Identification System

MSc Data Science – Final Computing Project
Developed by: Hiten Kumar  
Institution: Arden University Berlin  
Project Repository: [ARDEN-UNIVERSITY-FINAL-PROJECT](https://github.com/HitenKumar786/ARDEN-UNIVERSITY-FINAL-PROJECT)



--









**1. Project Overview**

The **AI Career Intelligence System** is an intelligent, web-based application designed to analyze resumes, evaluate their relevance to job descriptions, identify technical skill gaps, and provide explainable insights into candidate–job compatibility.

The project combines Natural Language Processing (NLP), Machine Learning, and Transformer-Based Semantic Similarity** to support more meaningful comparisons between candidate qualifications and employer requirements.

Traditional resume screening methods frequently rely on exact keyword matching. Such approaches can overlook candidates who describe relevant experience using different terminology or contextual expressions.

This project addresses that limitation by integrating two complementary matching approaches:

- TF-IDF and Cosine Similarity:** Measures lexical similarity based on the importance of words appearing in resumes and job descriptions.
- **Sentence-BERT (SBERT):** Measures semantic similarity by representing text as dense vector embeddings and comparing contextual meaning.

The system also incorporates automated technical skill extraction, skill gap identification, and an explainability component to help users understand the factors contributing to their matching results.

The application is developed using **Python and Flask**, providing an accessible interface through which users can upload resumes, submit job descriptions, and obtain structured analysis results.

The project is intended as an academic prototype for investigating explainable AI-assisted career analysis rather than a production-ready recruitment decision system.

## 2. Project Objectives

The primary objective is to design, implement, and evaluate an AI-powered career intelligence prototype that provides interpretable comparisons between resumes and job descriptions.

The specific objectives are:

1. Develop a resume parsing module capable of extracting text from PDF, DOCX, and TXT documents.
2. Implement text preprocessing to normalize resume and job-description content.
3. Identify relevant technical skills using a predefined skill taxonomy.
4. Implement traditional lexical matching using TF-IDF and cosine similarity.
5. Implement semantic matching using Sentence-BERT embeddings.
6. Identify matching, missing, and additional skills.
7. Generate understandable explanations of matching results.
8. Integrate the components into a Flask-based web application.
9. Validate individual modules using automated tests.
10. Establish an evaluation framework for comparing matching methods.

## 3. Key Features

### 3.1 Automated Resume Parsing

The resume parser extracts readable text from supported document formats:

- PDF
- DOCX
- TXT

The implementation uses PyMuPDF and python-docx for document processing.

The extracted text becomes the input for subsequent preprocessing, skill extraction, and matching operations.

### 3.2 Text Preprocessing

The text preprocessing module prepares resume and job-description content for analysis.

It performs normalization and cleaning while preserving meaningful technical terminology.

This helps reduce formatting inconsistencies and improves the quality of downstream text comparisons.

### 3.3 Technical Skill Extraction

The skill extraction module identifies relevant technical skills from resumes and job descriptions using a predefined taxonomy.

Examples of technical skills include:

- Python
- SQL
- Machine Learning
- Data Science
- Docker
- AWS

The resulting skill sets support the skill gap analysis and explainability components.

Because this module is taxonomy-based, its ability to recognize skills depends on the coverage and quality of the predefined vocabulary.

### 3.4 TF-IDF-Based Resume Matching

The system implements **Term Frequency–Inverse Document Frequency (TF-IDF)** to represent resume and job-description text numerically.

Cosine similarity is then used to calculate their lexical similarity.

This approach provides a traditional machine-learning baseline for assessing how closely the vocabulary of a resume corresponds to the vocabulary of a job description.

**Advantages:**

- Computationally efficient.
- Interpretable lexical matching.
- Useful as a baseline for comparison.

**Limitations:**

- Sensitive to differences in terminology.
- Does not directly understand semantic relationships.
- May underestimate relevance when similar concepts are expressed using different words.

### 3.5 Sentence-BERT Semantic Matching

To address limitations of keyword-based matching, the system integrates **Sentence-BERT (SBERT)**.

The implemented model is:

`sentence-transformers/all-MiniLM-L6-v2`

Sentence-BERT transforms text into dense numerical embeddings that capture semantic relationships.

Cosine similarity between the resume and job-description embeddings is used to estimate semantic relevance.

This allows the system to compare text beyond exact keyword overlap.

**Advantages:**

- Context-aware text representation.
- Better handling of semantically related terminology.
- Useful for comparing resumes and job descriptions with different wording.

**Limitations:**

- Requires more computational resources than TF-IDF.
- Similarity scores are not calibrated probabilities of hiring success.
- Performance depends on the pretrained model and the characteristics of the evaluated data.

### 3.6 Automated Skill Gap Analysis

The skill gap module compares the technical skills identified in a candidate's resume against those required by a job description.

It produces three categories:

**Matching Skills:** Skills present in both the resume and job description.

**Missing Skills:** Skills required by the job description but not detected in the resume.

**Additional Skills:** Skills detected in the resume but not explicitly identified in the job description.

The system also calculates a skill coverage percentage:

**Skill Coverage (%) = (Number of Matching Skills / Number of Required Skills) × 100**

For example:

Candidate skills: Python, SQL, Docker

Required skills: Python, SQL, AWS, Docker

Results:

- Matching skills: Python, SQL, Docker
- Missing skills: AWS
- Skill coverage: 75%

Skill coverage represents the proportion of detected job requirements covered by detected resume skills. It should not be interpreted as a comprehensive measure of candidate suitability.

### 3.7 Explainable Matching Results

The explainability module combines outputs from:

- TF-IDF matching
- Sentence-BERT matching
- Skill gap analysis

It generates human-readable explanations to help users interpret the results.

The explanations describe relevant matching signals and highlight identified skill gaps.

This component is designed to improve transparency compared with displaying similarity scores alone.

The current explanations are generated from the system's computed results and predefined logic; they are not produced by a generative large language model.

### 3.8 Flask Web Interface

The system includes a browser-based interface developed using:

- Flask
- HTML
- CSS

Users can upload a resume, enter a job description, and initiate an analysis.

The application processes the submitted information through the backend modules and presents the resulting matching and skill analysis.

---

## 4. System Architecture

The system follows a modular architecture.

```text
                   USER
                     |
                     v
              Flask Web Interface
                     |
                     v
          Resume Upload + Job Description
                     |
                     v
               Resume Parser
                     |
                     v
             Text Preprocessing
                     |
          +----------+-----------+
          |                      |
          v                      v
    Skill Extraction       Text Matching
          |                      |
          |              +-------+-------+
          |              |               |
          |              v               v
          |          TF-IDF           Sentence-BERT
          |          Matching         Matching
          |              |               |
          |              +-------+-------+
          |                      |
          v                      v
    Skill Gap Analysis     Similarity Scores
          |                      |
          +----------+-----------+
                     |
                     v
             Explainability Module
                     |
                     v
              Analysis Results
                     |
                     v
                 USER
```

Each component is implemented separately to support modular development, unit testing, and future improvements.

## 5. Technology Stack

| Category | Technology |
|---|---|
| Programming Language | Python 3.11 |
| Web Framework | Flask |
| Natural Language Processing | Python text processing |
| Lexical Matching | TF-IDF |
| Similarity Calculation | Cosine Similarity |
| Semantic Matching | Sentence-BERT |
| Transformer Model | all-MiniLM-L6-v2 |
| Machine Learning | Scikit-learn |
| Deep Learning Backend | PyTorch |
| PDF Processing | PyMuPDF |
| DOCX Processing | python-docx |
| Data Processing | NumPy, Pandas |
| Automated Testing | Pytest |
| Frontend | HTML, CSS |
| Production WSGI Server | Gunicorn |
| Version Control | Git, GitHub |

## 6. Project Structure

```text
AI_Career_Intelligence_System/
|
|-- app.py
|-- config.py
|-- requirements.txt
|-- .gitignore
|
|-- modules/
|   |-- __init__.py
|   |-- resume_parser.py
|   |-- text_preprocessor.py
|   |-- skill_extractor.py
|   |-- tfidf_matcher.py
|   |-- semantic_matcher.py
|   |-- skill_gap.py
|   |-- explainability.py
|
|-- templates/
|   |-- index.html
|
|-- static/
|   |-- style.css
|
|-- tests/
|   |-- test_resume_parser.py
|   |-- test_text_preprocessor.py
|   |-- test_skill_extractor.py
|   |-- test_tfidf_matcher.py
|   |-- test_semantic_matcher.py
|   |-- test_skill_gap.py
|   |-- test_explainability.py
|
|-- evaluation/
|   |-- __init__.py
|   |-- dataset.csv
|   |-- evaluate.py
|
|-- uploads/
|   |-- .gitkeep
```

### Main Components

**app.py:** Flask application entry point, request handling, and integration of backend analysis modules.

**config.py:** Central application configuration.

**modules/:** Independent Python modules implementing document parsing, preprocessing, skill extraction, similarity calculations, skill gap analysis, and explainability.

**templates/:** HTML templates for the user interface.

**static/:** Stylesheets and other static resources.

**tests/:** Automated tests for individual system components.

**evaluation/:** Evaluation dataset and evaluation script.

**uploads/:** Temporary storage directory used during resume processing.

---

## 7. Installation and Local Setup

### Prerequisites

Before running the application, ensure that the following are installed:

- Python 3.11
- Git
- pip
- A suitable code editor, such as Visual Studio Code

### Step 1 — Clone the Repository

```bash
git clone https://github.com/HitenKumar786/ARDEN-UNIVERSITY-FINAL-PROJECT.git
```

Navigate to the project directory:

```bash
cd ARDEN-UNIVERSITY-FINAL-PROJECT
```

### Step 2 — Create a Virtual Environment

On Windows:

```powershell
py -3.11 -m venv venv
```

Activate the environment:

```powershell
.\venv\Scripts\Activate.ps1
```

On Linux or macOS:

```bash
python3.11 -m venv venv
source venv/bin/activate
```

### Step 3 — Install Dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

The initial installation may take some time because Sentence-BERT depends on PyTorch and other machine-learning libraries.

### Step 4 — Run the Application

```bash
python app.py
```

By default, the Flask development server is typically accessible at:

`http://127.0.0.1:5000`

Open this address in a browser to access the application.

### Step 5 — Analyze a Resume

1. Open the application in your browser.
2. Upload a supported resume file.
3. Enter or paste a job description.
4. Submit the analysis request.
5. Review the similarity scores, identified skills, skill gaps, and explanations.

---

## 8. Automated Testing

The project uses **Pytest** for automated testing.

Individual tests cover the major backend modules, including:

- Resume parsing
- Text preprocessing
- Skill extraction
- TF-IDF matching
- Semantic matching
- Skill gap analysis
- Explainability

To execute the test suite:

```bash
python -m pytest tests/ -v
```

### Test Results

During development, the complete automated test suite was executed successfully.

**36 tests passed.**

These tests provide evidence that the tested components behave as expected for their defined test cases.

However, passing unit tests does not independently establish real-world matching accuracy, fairness, or production reliability.

---

## 9. Evaluation Framework

The project includes an evaluation directory containing:

- `dataset.csv`
- `evaluate.py`

The evaluation framework supports systematic examination of resume–job matching behavior.

The two implemented similarity approaches are:

**TF-IDF:** Lexical similarity baseline.

**Sentence-BERT:** Semantic similarity approach.

An appropriate evaluation can investigate:

- Similarity score distributions.
- Agreement between the two matching methods.
- Differences between lexical and semantic relevance.
- Skill extraction and skill coverage behavior.
- Interpretability of the generated explanations.

Where independently labeled resume–job pairs are available, further evaluation can assess how well the system's scores correspond to human relevance judgments.

The presence of evaluation scripts should not be interpreted as evidence of a particular accuracy level. Quantitative performance conclusions require documented evaluation data, metrics, and results.

---

## 10. Example Use Case

Consider a candidate applying for a Data Scientist position.

**Candidate Resume Skills:**

Python, SQL, Machine Learning, Docker

**Job Requirements:**

Python, SQL, Machine Learning, AWS, Docker

The system identifies:

**Matching Skills:**
- Python
- SQL
- Machine Learning
- Docker

**Missing Skill:**
- AWS

**Skill Coverage:** 80%

In addition, the TF-IDF and Sentence-BERT modules calculate lexical and semantic similarity scores for the supplied texts.

The explainability module then uses these results to produce an understandable interpretation of the comparison.

This example illustrates the intended workflow. Actual results depend on the complete resume and job-description content.

---

## 11. Current Implementation Scope

The current prototype implements resume parsing, NLP preprocessing, technical skill extraction, lexical matching, semantic matching, skill gap analysis, and rule-based explainability.

The original research direction also considered retrieval-augmented career intelligence and salary forecasting.

However, the current implementation does **not** include:

- A complete Retrieval-Augmented Generation (RAG) pipeline.
- An LLM-based recommendation generator.
- A vector database for retrieving external career knowledge.
- Salary prediction or salary forecasting.
- Automated hiring or recruitment decisions.

The implemented scope focuses on a testable and explainable resume–job matching prototype.

These distinctions are important for accurately describing the system's functionality and research contributions.

---

## 12. Deployment

The application is designed to run locally using Flask and can also be deployed to a compatible cloud hosting environment.

For production-style hosting, the project includes Gunicorn as a WSGI server dependency.

Example Linux startup command:

```bash
gunicorn --bind 0.0.0.0:${PORT:-8000} --workers 1 --threads 2 --timeout 180 app:app
```

### Cloud Resource Requirements

Sentence-BERT and PyTorch can require substantial memory during model initialization and inference.

During an attempted deployment on Render's free hosting tier:

- Dependency installation and the build process completed successfully.
- Application deployment exceeded the available 512 MiB memory limit.
- The service was therefore not successfully deployed on that instance.

A cloud environment with greater available memory or a more optimized inference configuration may be required.

**Deployment status:** Local prototype implemented and tested; public cloud deployment remains in progress.

---

## 13. Limitations

Although the system demonstrates the integration of traditional NLP and transformer-based matching techniques, several limitations remain.

### Skill Extraction Coverage

The taxonomy-based skill extractor may not recognize every technical skill, abbreviation, or newly emerging technology.

### Semantic Model Limitations

Sentence-BERT provides general-purpose semantic representations, but it is not specifically trained or validated for all recruitment scenarios.

### Similarity Score Interpretation

Similarity percentages indicate computed text similarity. They do not represent the probability that a candidate will be hired or succeed in a particular role.

### Resume Information Quality

The system relies on information provided in resumes and job descriptions. Missing or ambiguous information can affect results.

### Computational Requirements

Transformer-based models consume more memory and processing resources than traditional lexical matching methods.

### Fairness and Bias

The system has not been established as free from bias. Any real-world employment application would require additional fairness, privacy, and reliability evaluation.

### Academic Prototype Scope

The system is designed for research, demonstration, and educational use rather than autonomous employment decision-making.

---

## 14. Future Improvements

Several extensions could enhance the functionality and research value of the system.

### Retrieval-Augmented Generation (RAG)

Introduce a curated career knowledge base and a retrieval component to provide evidence-grounded recommendations.

### LLM-Based Career Guidance

Integrate a language model to generate personalized recommendations based on retrieved evidence and identified skill gaps.

### Salary Forecasting

Develop a salary prediction component using suitable German labor-market datasets and documented evaluation procedures.

### Expanded Skill Recognition

Improve technical skill extraction using transformer-based named entity recognition or more comprehensive skill taxonomies.

### Enhanced Evaluation

Use human-annotated resume–job relevance datasets and additional quantitative evaluation metrics.

### Deployment Optimization

Reduce model memory usage through CPU-specific dependencies, model optimization, and more efficient inference configurations.

### Improved User Experience

Introduce additional visualizations, downloadable reports, and clearer explanations of matching results.

---

## 15. Ethical Considerations

The system processes resume information that may contain personal data.

Appropriate use requires attention to:

- Data privacy and confidentiality.
- Secure document handling.
- Minimization of unnecessary personal data collection.
- Transparency of algorithmic outputs.
- Potential bias in AI-assisted recruitment.
- Human oversight of employment-related decisions.

The system should be used as a decision-support or career-analysis tool, not as the sole basis for accepting or rejecting job applicants.

---

## 16. Academic Context

This project was developed as part of the **MSc Data Science programme at Arden University Berlin**.

The implementation demonstrates practical integration of:

- Natural Language Processing
- Machine Learning
- Transformer-Based Language Models
- Semantic Text Similarity
- Explainable AI Techniques
- Python Software Engineering
- Web Application Development
- Automated Software Testing

The project provides a foundation for academic evaluation of traditional and transformer-based resume–job matching methods.

---

## 17. Author

**Hiten Kumar**  
MSc Data Science  
Arden University Berlin

**GitHub:** [HitenKumar786](https://github.com/HitenKumar786)

**Repository:** [ARDEN-UNIVERSITY-FINAL-PROJECT](https://github.com/HitenKumar786/ARDEN-UNIVERSITY-FINAL-PROJECT)

---

## 18. Project Status

**Backend implementation:** Completed  
**Web interface:** Implemented  
**Automated testing:** 36 tests passed  
**GitHub repository:** Available  
**Cloud deployment:** In progress  
**Dissertation evaluation and documentation:** In progress

---

*Developed for academic research and demonstration as part of the MSc Data Science Computing Project at Arden University Berlin.*
