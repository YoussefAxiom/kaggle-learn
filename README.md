# Kaggle Learn — index

One row per Kaggle Learn course, with the repository that holds its work. This repository is the index, not a second copy: each course has its own repository with the code, the run output and the certificate.

Profile: [kaggle.com/youssefahmed8908](https://www.kaggle.com/youssefahmed8908) — badges **Learner** and **Python Coder** are shown there.

| course | status | repository |
| --- | --- | --- |
| Python | completed | [kaggle-python](https://github.com/YoussefAxiom/kaggle-python) — a Titanic passenger report in plain Python, no pandas, no numpy |
| Intro to Machine Learning | completed | [kaggle-intro-machine-learning](https://github.com/YoussefAxiom/kaggle-intro-machine-learning) — first model on the Titanic data, decision tree and random forest, scored on held-out rows |
| Intermediate Machine Learning | completed | [kaggle-intermediate-machine-learning](https://github.com/YoussefAxiom/kaggle-intermediate-machine-learning) — pipelines, imputation, k-fold cross-validation and a deliberate leakage demo |
| Pandas | completed | [kaggle-pandas-walkthrough](https://github.com/YoussefAxiom/kaggle-pandas-walkthrough) — the six lessons as functions over a small CSV, with 7 tests |

The exact status of every row, and what "completed" means here, is in [STATUS.md](STATUS.md).

## What CI checks

This repository holds an index, not code, so its CI checks the one thing the index claims: that every repository it points at exists and that every course row is present. `python3 check_index.py` reads the links out of this README and STATUS.md and requests each one; a missing repository or a missing course row fails the build. It does not run notebooks, because there are none here - the code lives in the per-course repositories.

---

# كورسات Kaggle Learn — فهرس

صف لكل كورس من Kaggle Learn، مع الريبو اللي فيه شغله. الريبو ده فهرس، مش نسخة تانية: كل كورس ليه ريبو مستقل فيه الكود ومخرجات التشغيل والشهادة.

البروفايل: [kaggle.com/youssefahmed8908](https://www.kaggle.com/youssefahmed8908) — وعليه بادج **Learner** و**Python Coder**.

| الكورس | الحالة | الريبو |
| --- | --- | --- |
| Python | مكتمل | [kaggle-python](https://github.com/YoussefAxiom/kaggle-python) |
| Intro to Machine Learning | مكتمل | [kaggle-intro-machine-learning](https://github.com/YoussefAxiom/kaggle-intro-machine-learning) |
| Intermediate Machine Learning | مكتمل | [kaggle-intermediate-machine-learning](https://github.com/YoussefAxiom/kaggle-intermediate-machine-learning) |
| Pandas | مكتمل | [kaggle-pandas-walkthrough](https://github.com/YoussefAxiom/kaggle-pandas-walkthrough) — دروس الكورس الستة كدوال على ملف CSV صغير، مع ٧ اختبارات |

حالة كل صف بالتفصيل، ومعنى "مكتمل" هنا، في [STATUS.md](STATUS.md).

## Interview question

**An index repository can lie quietly. What keeps this one honest?**

Every row points at a repository that either exists with its code and certificate or does not exist at all, and the row says which. Pandas is listed as in progress with no repository, on purpose: an index that lists a repository before it exists is a broken link pretending to be a plan. The status file is the second check - it repeats each row with the evidence that backs it.
