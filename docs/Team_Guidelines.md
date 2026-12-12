# InterviewIQ – Team Development Guidelines

## 1. Project Overview

**Project:** InterviewIQ – An Adaptive AI-Based Mock Interview and Personalised Candidate Performance Evaluation System Using NLP and Speech Analytics.

**Team Size:** 6 Members

**Technology Stack:**
- Python 3.11
- Streamlit
- SQLite
- Scikit-learn
- Sentence Transformers
- Faster-Whisper
- PyMuPDF
- python-docx
- Plotly

## 2. Team Responsibilities

| Member | Responsibility | Folder Ownership |
|---|---|---|
| Member 1 | Frontend Development | `frontend/` |
| Member 2 | Backend + Database | `backend/` |
| Member 3 | NLP and Answer Evaluation | `modules/nlp/` |
| Member 4 | Speech Processing | `modules/speech/` |
| Member 5 | Resume Processing | `modules/resume/` |
| Member 6 | Interview Intelligence and Feedback | `modules/interview/`, `modules/feedback/` |

The project leader coordinates integration, reviews Pull Requests and maintains the main branch.

## 3. Development Rules

1. Every member must work on their assigned feature branch.
2. Do not directly push development changes to `main`.
3. Create a Pull Request when a feature is ready.
4. Test your code before requesting a review.
5. Do not modify another member's module without coordination.
6. Inform the team before changing shared interfaces.
7. Keep functions small and use meaningful names.
8. Add comments and documentation where necessary.

## 4. Git Branch Naming

- `feature/frontend`
- `feature/backend-database`
- `feature/nlp-evaluation`
- `feature/speech-processing`
- `feature/resume-processing`
- `feature/interview-feedback`

## 5. Evaluation Fairness Rules

InterviewIQ must distinguish technical knowledge from communication development.

- Technical knowledge and communication scores must be separate.
- Weak English, accent, hesitation or stammering must not automatically reduce technical scores.
- Unclear audio or unreliable transcription must trigger a retry or text fallback.
- Do not infer intelligence, personality or emotions from voice.
- Feedback must be constructive and explain how scores were produced.

## 6. Security and Privacy

- Never commit API keys, passwords or `.env` files.
- Never commit real candidate resumes or private interview recordings.
- Do not commit local SQLite database files.
- Use synthetic or consented sample data for demonstrations.

## 7. Integration Process

1. Develop features independently.
2. Test individual modules.
3. Push changes to the assigned feature branch.
4. Open a Pull Request against `main`.
5. Project leader reviews and tests the changes.
6. Resolve conflicts before merging.
7. Test the integrated application after merging.

## 8. Communication

All members must communicate interface changes, blockers and integration requirements before modifying shared components.

**Goal:** Build a modular, reliable, fair and demonstrable AI-based interview preparation system.