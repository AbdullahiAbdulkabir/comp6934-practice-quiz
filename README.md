# COMP 6934 practice questions

Self-made practice questions for COMP 6934 Introduction to Data Visualization, covering Lectures 1 to 24 and Assignments 1 to 6.

- `quiz.html` is the exam-style practice app: 370 questions written in the style of the course quizzes (four options, one answer or select all that apply with one to four correct, marked all or nothing).
- `bank.html` is the first, larger drill bank: 985 questions with more detail and more code than the course quizzes ask for. `question_bank.md` is the same set in printable form.
- `questions_v2/` and `questions/` hold the two question sets as JSON.
- `python3 build_quiz.py` rebuilds the pages from the JSON files.
- `summary/` holds the revision notes for each lecture as HTML sections, and `python3 build_summary.py` turns them into `course_summary.pdf` (needs Google Chrome for the PDF step).

Both pages are single files with no dependencies; open them in a browser.

The answer keys were written from the lecture notes. The exam-style set was also answered blind by a second pass and compared with the key, but check anything that looks wrong against the lecture it cites. Course slides, notebooks, datasets and the instructor's own quiz questions are not included.
