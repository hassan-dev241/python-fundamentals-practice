# Python Fundamentals Practice

My Python practice exercises in one place, organized by topic.

| Folder | What's inside | Originally from |
|---|---|---|
| [00-basics](00-basics) | Basic data types and type conversion | `AI_BUILDERS_PYTHON`, `AI_BUILDERS3_PYTHON` |
| [01-conditions](01-conditions) | `if` / `elif` / `else`, nested conditions and logical operators | `conditions_statements`, `AI_BUILDERS_PYTHON` |
| [02-collections](02-collections) | Lists, sets, tuples and dictionaries | `Collection_Excercices`, `AI_BUILDERS_PYTHON` |
| [03-student-data-project](03-student-data-project) | [Student score report](03-student-data-project/student_score_report.py): analyses a small student dataset with loops, comprehensions and functions, and ranks students by average score | `AI_Python_Practice`, `AI_Python_module0` |
| [04-loops](04-loops) | `for` and `while` loops, `break` / `continue`, nested loops | `AI_BUILDERS_PYTHON`, `AI_BUILDERS3_PYTHON` |
| [05-numpy](05-numpy) | [NumPy notebook](05-numpy/Numpy.ipynb): arrays, indexing, arithmetic, broadcasting, aggregation and speed comparisons | `AI_DataAnalysis` |

## Run an exercise

```bash
python 02-collections/lists.py
python 03-student-data-project/student_score_report.py
```

For the NumPy notebook:

```bash
pip install numpy notebook
jupyter notebook 05-numpy/Numpy.ipynb
```

Run its cells one at a time. Four of them combine arrays with incompatible shapes and show the resulting error, so **Run All** stops at the first one.
