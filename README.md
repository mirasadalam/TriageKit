# TriageKit

Route short support messages to Billing, Access or Technical. A multinomial naive Bayes model learns from 24 synthetic tickets. Unknown inputs and scores below 0.70 go to a human.

Run `python model.py` for a threshold comparison and confusion counts. On 12 synthetic holdout tickets the default routes 7 correctly and defers 5. At 0.50 it routes 11 and makes one error. Try “invoice missing” to explore ambiguity.

Edit train.csv to add labeled examples and restart. Keep holdout.csv separate. Scores are uncalibrated and the sample is too small to estimate production accuracy. Repeated words can inflate scores. Before deployment, evaluate per-team recall on new, anonymized tickets.

## Browser demo on port 8041

From the extracted project directory with Python 3.10 or newer, run

```sh
python -m unittest -v
python app.py
```

Open the localhost URL printed in the terminal. Stop with Ctrl+C. No packages or keys required. Use sample queries only because browser history and local request logs can retain query text.
