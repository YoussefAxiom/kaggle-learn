# Kaggle Learn — notebooks and badges

Kaggle Learn courses, one folder each, with a notebook that runs top to bottom and checks its own numbers. The account these belong to is [kaggle.com/youssefahmed8908](https://www.kaggle.com/youssefahmed8908), which carries the **Learner** and **Python Coder** badges.

| course | folder | notebook |
| --- | --- | --- |
| Python | [`python/`](python/README.md) | functions, lists, dicts, strings, comprehensions, errors |
| Pandas | [`pandas/`](pandas/README.md) | selecting, missing values, group-by, pivot tables |
| Intro to Machine Learning | [`intro-to-ml/`](intro-to-ml/README.md) | one tree, underfit, overfit, a forest |
| Intermediate Machine Learning | [`intermediate-ml/`](intermediate-ml/README.md) | imputers, encoders, pipelines, cross-validation |

Status of every row, including what is finished and what is still in progress: [STATUS.md](STATUS.md).

## Run it

```bash
pip install -r requirements.txt
jupyter nbconvert --to notebook --execute --inplace python/notebook.ipynb
```

Swap the path for any other notebook. Each one executes in a few seconds and needs no data files: the tables are built inside the notebook from a fixed seed, so the numbers are the same on every machine.

## Why the notebooks are written here rather than copied

A course notebook that came with the course proves the course ran. A notebook written from the material, on data you build yourself, proves you can do it without the scaffolding. Each one ends its sections with `assert`, so a wrong result stops the notebook instead of printing a plausible number, and CI executes all four on every push.

---

# كورسات Kaggle Learn — نوتبوكات وبادجات

كورسات Kaggle Learn، فولدر لكل كورس، وكل فولدر فيه نوتبوك بيشتغل من أوله لآخره وبيتحقق من أرقامه بنفسه. الحساب اللي الكورسات دي عليه: [kaggle.com/youssefahmed8908](https://www.kaggle.com/youssefahmed8908)، وعليه بادج **Learner** وبادج **Python Coder**.

| الكورس | الفولدر | النوتبوك |
| --- | --- | --- |
| Python | [`python/`](python/README.md) | دوال، قوائم، قواميس، نصوص، comprehensions، أخطاء |
| Pandas | [`pandas/`](pandas/README.md) | اختيار، قيم ناقصة، group-by، pivot tables |
| Intro to Machine Learning | [`intro-to-ml/`](intro-to-ml/README.md) | شجرة واحدة، underfitting، overfitting، غابة |
| Intermediate Machine Learning | [`intermediate-ml/`](intermediate-ml/README.md) | تعويض الناقص، ترميز، pipelines، cross-validation |

حالة كل صف — إيه اللي خلص وإيه اللي لسه شغال — في [STATUS.md](STATUS.md).

**التشغيل:**

```bash
pip install -r requirements.txt
jupyter nbconvert --to notebook --execute --inplace python/notebook.ipynb
```

**ليه النوتبوكات مكتوبة هنا مش منقولة:** نوتبوك جاي مع الكورس يثبت إن الكورس اتشغّل؛ نوتبوك مكتوب من المادة على بيانات تبنيها بنفسك يثبت إنك تقدر تعملها من غير السقالة. كل نوتبوك بيقفل أقسامه بـ`assert`، فنتيجة غلط بتوقف النوتبوك بدل ما تطبع رقم يبان معقول، والـCI بيشغّل الأربعة مع كل push.
