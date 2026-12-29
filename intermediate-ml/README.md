# Intermediate Machine Learning

The parts that break a first model: missing values, text columns, and a single validation split that happens to be lucky.

The notebook builds a pipeline that imputes numbers with the median, imputes and one-hot encodes categories, fits a forest on top, and then scores it with five-fold cross-validation instead of trusting one split.

```bash
jupyter nbconvert --to notebook --execute --inplace intermediate-ml/notebook.ipynb
```

What it taught me: the pipeline is the deliverable. One `fit` handles the missing ages, the missing heating values and the text columns, and the same object is what gets scored, so the model can be run again on new rows instead of only in the notebook that made it.
