# Data Cleaning, ETL, and Data Quality

ETL stands for Extract, Transform, and Load. Extraction reads source files, databases, or APIs. Transformation cleans and standardizes fields, checks types, removes duplicates, resolves inconsistent codes, and creates useful derived values. Loading writes trustworthy data into a warehouse, analytics model, or database.

Common quality problems include missing values, inconsistent date formats, outliers, and duplicate records. Missing values should not be filled automatically without considering their meaning. One approach is to use a documented default, another is to exclude invalid rows, and a third is to keep a missingness indicator. Always record what was changed.

Avoid data leakage in predictive modeling. Leakage occurs when information unavailable at the moment of prediction enters training features. For example, using the final refund decision to predict a refund at the time of initial purchase would be leakage. A reproducible ETL pipeline keeps raw data intact, creates a cleaned output, and reports row counts and quality checks.
