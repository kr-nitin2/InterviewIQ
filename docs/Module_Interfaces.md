# InterviewIQ – Module Interfaces and Integration Contract

## 1. Purpose

This document defines the responsibilities, function interfaces, input formats and output formats for all InterviewIQ modules.

All six team members must follow these interfaces while developing their assigned modules.

**Main objective:** Develop modules independently and integrate them into one working application with minimal code conflicts.

## 2. Project Architecture

The application follows this flow:

1. Frontend collects candidate information and interview responses.
2. Backend coordinates application logic and database operations.
3. Interview module selects appropriate questions.
4. Resume module extracts candidate information from uploaded resumes.
5. Speech module converts voice responses into text.
6. NLP module evaluates answer relevance and technical knowledge.
7. Feedback module generates performance reports and recommendations.
8. Backend saves interview results in SQLite.
9. Frontend displays results and progress.

## 3. Module Responsibilities and Interfaces

### Member 1 – Frontend Development

**Folder:** `frontend/`

**Responsibilities:**
- Develop the Streamlit user interface.
- Create interview setup and question-answer screens.
- Provide resume upload and text/voice answer options.
- Display evaluation results, reports and progress charts.
- Connect UI components with backend services.

**Expected interface:**

```python
def main():
    """Launch the InterviewIQ application."""
```

**Rules:**
- Do not implement NLP or speech-processing algorithms inside frontend files.
- Do not directly execute database queries.
- Call backend services to perform application operations.

### Member 2 – Backend and Database

**Folder:** `backend/`

**Responsibilities:**
- Manage application-level business logic.
- Create and maintain SQLite database tables.
- Handle candidate profiles and interview sessions.
- Store questions, answers, evaluations and reports.
- Retrieve previous interview results.
- Coordinate calls to different modules.

**Suggested database entities:**
- Candidate
- InterviewSession
- Question
- Answer
- Evaluation
- InterviewReport

**Expected interface:**

```python
def create_interview_session(candidate_id, role, difficulty):
    """Create and return a new interview session."""

def save_answer(session_id, question_id, answer_text):
    """Save a candidate's answer."""

def save_evaluation(session_id, question_id, evaluation):
    """Save evaluation results."""

def get_interview_history(candidate_id):
    """Return previous interview sessions."""
```

SQLite will be accessed using Python's built-in `sqlite3` module.

### Member 3 – NLP and Answer Evaluation

**Folder:** `modules/nlp/`

**Responsibilities:**
- Preprocess candidate answers.
- Calculate semantic similarity.
- Evaluate answer relevance.
- Identify expected concepts present in the answer.
- Identify missing concepts.
- Generate technical knowledge feedback.

**Expected interface:**

```python
def evaluate_answer(question, reference_answer, candidate_answer, expected_concepts):
    """
    Evaluate a candidate's answer.

    Returns:
        dict: Technical evaluation results.
    """
```

**Expected output format:**

```python
{
    "relevance_score": 85.0,
    "concept_coverage_score": 75.0,
    "technical_score": 80.0,
    "matched_concepts": ["Python", "OOP"],
    "missing_concepts": ["Inheritance"],
    "feedback": "Good understanding, but inheritance needs improvement."
}
```

Scores are illustrative examples, not fixed evaluation results.

### Member 4 – Speech Processing

**Folder:** `modules/speech/`

**Responsibilities:**
- Accept recorded audio.
- Convert speech into text using Faster-Whisper.
- Check transcription reliability.
- Calculate basic speech metrics where technically reliable.
- Identify possible transcription problems.
- Support retry and text-answer fallback.

**Expected interface:**

```python
def transcribe_audio(audio_path):
    """
    Convert an audio file into text.

    Returns:
        dict: Transcription and reliability information.
    """
```

**Expected output format:**

```python
{
    "transcript": "Python is a programming language.",
    "language": "en",
    "transcription_reliable": True,
    "needs_retry": False,
    "message": "Transcription completed successfully."
}
```

**Fairness rules:**
- Accent must not reduce technical scores.
- Low audibility must not automatically reduce technical scores.
- Unreliable transcription must trigger a retry or text fallback.
- Speech metrics must be presented separately from technical knowledge.

### Member 5 – Resume Processing

**Folder:** `modules/resume/`

**Responsibilities:**
- Accept PDF and DOCX resumes.
- Extract resume text.
- Identify skills, education, projects and experience.
- Return structured candidate information.
- Support resume-based interview question generation.

**Expected interface:**

```python
def parse_resume(file_path):
    """
    Extract structured information from a resume.

    Returns:
        dict: Extracted resume information.
    """
```

**Expected output format:**

```python
{
    "skills": ["Python", "Machine Learning", "SQL"],
    "education": ["B.Tech Computer Science"],
    "projects": ["Machine Learning Project"],
    "experience": []
}
```

Missing information should be represented using empty lists or `None`, not invented values.

### Member 6 – Interview Intelligence and Feedback

**Folders:**
- `modules/interview/`
- `modules/feedback/`

**Responsibilities:**
- Maintain interview question categories.
- Select questions based on job role and difficulty.
- Support technical, HR and behavioural interviews.
- Implement adaptive question selection.
- Generate follow-up questions where appropriate.
- Combine module results into structured feedback.
- Generate personalised recommendations.

**Expected interfaces:**

```python
def select_question(role, category, difficulty, previous_question_ids):
    """Select an appropriate interview question."""

def generate_feedback(technical_evaluation, communication_metrics):
    """Generate separate technical and communication feedback."""
```

**Expected feedback structure:**

```python
{
    "technical_feedback": "Good understanding of the topic.",
    "communication_feedback": "Try organising your answer more clearly.",
    "strengths": ["Concept understanding"],
    "improvement_areas": ["Answer structure"],
    "recommendations": ["Practise explaining concepts with examples."]
}
```

## 4. Common Data Exchange Rules

All modules must exchange structured Python dictionaries or clearly documented data objects.

Rules:

1. Use consistent function names and parameter names.
2. Return predictable output structures.
3. Use numeric scores from 0 to 100 where applicable.
4. Use `None` or empty lists for unavailable information.
5. Handle errors with meaningful messages or documented exceptions.
6. Do not silently change another member's function interface.
7. Inform the team before changing an agreed interface.

## 5. Evaluation Fairness and Scoring

InterviewIQ must evaluate technical knowledge separately from communication development.

**Technical evaluation may consider:**
- Answer relevance.
- Correctness of concepts.
- Expected concept coverage.
- Completeness of the answer.

**Communication development may consider:**
- Answer organisation.
- Clarity of expression.
- Speaking pace, where reliable.
- Excessive filler words, where reliably detected.

**Mandatory rules:**
- Weak English must not automatically reduce technical scores.
- Accent, stammering and hesitation must not be treated as lack of knowledge.
- Unclear audio or unreliable transcription must trigger retry or text fallback.
- Never infer intelligence, personality or emotions from voice.
- Explain the basis of evaluation scores to candidates.

Technical and communication scores must remain separate in the final report.

## 6. Integration Rules

1. Each member develops their assigned module on their feature branch.
2. Each module must be tested independently.
3. Members must follow the agreed function interfaces.
4. Changes to shared interfaces require team discussion.
5. Completed work must be submitted through a Pull Request.
6. The project leader reviews and tests the code before merging.
7. Integration problems must be reported and resolved before final submission.

## 7. Development Priority

**Phase 1 – Minimum Working Application**
- Interview setup.
- Question selection.
- Text-based answers.
- NLP answer evaluation.
- Separate technical and communication feedback.
- SQLite result storage.

**Phase 2 – Additional Features**
- Resume parsing.
- Voice-to-text conversion.
- Adaptive question selection.
- Follow-up questions.
- Performance dashboard.

**Phase 3 – Final Improvements**
- Testing and bug fixing.
- Evaluation fairness checks.
- Report generation.
- Documentation and demonstration preparation.

## 8. Important Agreement

Before implementing a module, every member must understand its expected inputs, outputs and responsibilities.

The interfaces in this document are the initial integration contract. Any proposed changes must be discussed and approved by the team before implementation.

**Goal:** Build a modular, maintainable, fair and reliable AI-based mock interview and candidate performance evaluation system.