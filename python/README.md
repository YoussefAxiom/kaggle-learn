# Python

The Kaggle Python course, re-done as one runnable notebook: functions with default arguments, lists and the built-ins that replace manual loops, dictionaries as small databases, string slicing, comprehensions over records, and a `try` block that keeps a batch running.

Every section ends with an `assert`, so the notebook stops on a wrong answer instead of printing a number that looks fine.

```bash
jupyter nbconvert --to notebook --execute --inplace python/notebook.ipynb
```

What it taught me: the built-ins (`sum`, `max`, `sorted` with a key, dict comprehensions) are not shortcuts for style, they are the difference between six lines that can be wrong and one that cannot.
