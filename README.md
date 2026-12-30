📮 MailGuard — Spam & Scam Message Detector

<p align="center">
**An ML-powered application to detect spam, suspicious messages, and potential scams.**
</p>

<p align="center">
<img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python" alt="Python">
<img src="https://img.shields.io/badge/Machine%20Learning-scikit--learn-orange" alt="Machine Learning">
<img src="https://img.shields.io/badge/Framework-Streamlit-FF4B4B?logo=streamlit" alt="Streamlit">
<img src="https://img.shields.io/badge/Status-Active-success" alt="Status">
</p>

🚀 Overview

MailGuard is a machine learning-based spam and scam message detection application designed to help users identify potentially harmful or unwanted messages.

It analyzes message content using Natural Language Processing (NLP) and multiple machine learning algorithms to estimate the likelihood of a message being spam.

With an interactive Streamlit interface, users can paste a message, analyze its spam probability, inspect suspicious message characteristics, and compare predictions from different machine learning models.

The project currently uses the UCI SMS Spam Collection dataset for training and evaluation.

✨ Features
Spam Detection: Classifies messages as spam or legitimate.
Spam Probability Score: Displays the estimated probability of a message being spam.
Multiple ML Models: Compares six machine learning algorithms.
Model Selection: Allows users to switch between available trained models.
Suspicious Link Detection: Provides additional warnings when a message contains a link and requests sensitive actions.
Message Analysis: Extracts useful characteristics such as word count, character count, digit ratio, symbols, and URLs.
Model Comparison: Displays model performance on validation data.
Interactive Dashboard: Simple and intuitive Streamlit interface.
Custom Dataset Support: Allows users to include additional labeled messages during training.
🧠 Machine Learning Approach

MailGuard uses a combination of text-based features and message statistics to identify spam patterns.

1. Text Preprocessing

Messages are cleaned and normalized before feature extraction.

The preprocessing pipeline includes:

Lowercasing text.
URL normalization.
Email address normalization.
Currency symbol normalization.
Long number normalization.
2. Feature Extraction

The application uses TF-IDF vectorization to convert text into numerical features.

Two types of text features are extracted:

Word-level TF-IDF: Captures word and phrase patterns using word n-grams.
Character-level TF-IDF: Captures character patterns using character n-grams.

Additionally, nine message-level statistical features can be incorporated into the model.

3. Machine Learning Models

The training pipeline evaluates six algorithms:

Algorithm	Description
Multinomial Naive Bayes	Probabilistic text classification
Logistic Regression	Linear classification
Linear SVM	Margin-based classification
Random Forest	Ensemble learning
XGBoost	Gradient boosting
Neural Network (MLP)	Multi-layer perceptron

The models are evaluated using validation data, and the best-performing configuration is selected based on F1-score.

4. Evaluation

The training pipeline evaluates model performance using:

Precision
Recall
F1-score
Confusion Matrix

A classification threshold is selected using validation data before final evaluation on the test dataset.

🛠️ Tech Stack
Technology	Purpose
Python	Core programming language
Streamlit	Interactive web application
Scikit-learn	Machine learning and NLP
XGBoost	Gradient boosting classifier
Pandas	Data processing
NumPy	Numerical operations
Matplotlib	Model visualization
Joblib	Model serialization
Jupyter Notebook	Exploratory data analysis
📂 Project Structure
text
Mailguard/
│
├── data/
│   └── sms_spam_dataset_enriched_5572.csv
│
├── notebooks/
│   └── analysis.ipynb
│
├── reports/
│   ├── confusion_matrix.png
│   └── model_comparison.png
│
├── app.py
├── common.py
├── train.py
├── model.joblib
├── requirements.txt
├── runtime.txt
├── .gitignore
└── README.md

⚙️ Installation & Setup

Follow these steps to run MailGuard locally.

Prerequisites
Python 3.10 or later
Git
pip
1. Clone the Repository
bash
git clone https://github.com/sudarshanjha-dev/Mailguard.git

2. Navigate to the Project Directory
bash
cd Mailguard

3. Create a Virtual Environment
bash
python -m venv venv


Activate the environment:

Windows:

bash
venv\Scripts\activate


Linux / macOS:

bash
source venv/bin/activate

4. Install Dependencies
bash
pip install -r requirements.txt

5. Train the Machine Learning Model
bash
python train.py


This command trains and evaluates the models and generates the serialized model file (model.joblib).

6. Launch the Application
bash
streamlit run app.py


Open the local URL displayed in your terminal to access MailGuard.

💻 How to Use
Launch the application.
Enter or paste a message into the text area.
Click Check Message.
View the classification result.
Analyze the spam probability score.
Explore message characteristics and compare predictions from different models.

The application also provides sample messages to help users test its functionality.

📊 Training with Custom Data

MailGuard supports adding your own labeled messages to the training dataset.

Create a CSV file with the following columns:

Column	Description
text	Message content
label	Message classification (1 = Spam, 0 = Legitimate)

Example:

csv
text,label
"Congratulations! You won a free prize.",1
"Hey, are we meeting tomorrow?",0
"Your account needs verification. Click here.",1
"Please call me when you are available.",0


Train using your custom dataset:

bash
python train.py --extra mail.csv


The additional records are combined with the bundled dataset during training.

⚠️ Limitations
The current training dataset primarily contains SMS messages, not real-world email messages.
Email classification performance has not been independently validated.
Legitimate messages containing promotional or congratulatory language may sometimes be flagged as spam.
Machine learning predictions are probabilistic and cannot guarantee that a message is safe.
Users should independently verify suspicious links and requests for sensitive information.

Important: MailGuard is an experimental detection tool and should not be treated as a replacement for security software or human verification.

🔮 Future Improvements

Potential improvements include:

Add a larger and more diverse email spam dataset.
Improve phishing URL and domain detection.
Add explainable AI to highlight suspicious words and phrases.
Support bulk message analysis.
Add email file import functionality.
Improve model evaluation using real-world email datasets.
Deploy the application with a public web interface.
🤝 Contributing

Contributions, suggestions, and improvements are welcome!

Fork the repository.
Create a new feature branch.
Commit your changes.
Push the branch.
Open a Pull Request.
👨‍💻 Author

Sudarshan Jha

GitHub: @sudarshanjha-dev
📄 License

No license is currently specified in this repository. Add a license file if you want to define permissions for using, modifying, and distributing this project.

<p align="center">
⭐ If you find MailGuard useful, consider giving the repository a star!
</p>
