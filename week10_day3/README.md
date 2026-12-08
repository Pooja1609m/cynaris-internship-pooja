

\# W10D3 - Anomaly Detection



\## Objective

Detect unusual Indian retail sales transactions using Isolation Forest and statistical Z-score methods.



\## Dataset

\- Simulated Indian retail transaction data

\- Total transactions: 206

\- Features: Transaction ID and Sales Amount (INR)



\## Methods Used



\### 1. Statistical Method (Z-score)

Calculated how far each transaction is from the mean. Transactions with an absolute Z-score greater than 3 were flagged.



\### 2. Isolation Forest

Used an unsupervised machine learning algorithm to identify unusual transaction patterns.



\### 3. Combined Detection

Combined both methods using a logical OR to identify suspicious transactions.



\## Results

\- Total transactions: 206

\- Z-score anomalies: 5

\- Isolation Forest anomalies: 7

\- Combined anomalies: 7



\## Deliverables

\- anomaly\_detection.py

\- data/retail\_transactions.csv

\- outputs/anomaly\_detection\_results.csv

\- outputs/anomaly\_detection.png



\## Business Application

Indian retailers, banks and e-commerce companies can use anomaly detection to identify unusual transactions, potential fraud, billing errors and unexpected sales patterns.



\## Limitation

The dataset is simulated for educational purposes. Detected anomalies are not confirmed fraud cases.



\## Technologies

Python, Pandas, NumPy, Matplotlib and Scikit-learn.



