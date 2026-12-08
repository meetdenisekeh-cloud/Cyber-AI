# Cyber AI — Smart SMS Spam Detection

Cyber AI is a Streamlit application that uses natural language processing (NLP) and a trained machine-learning model to classify SMS messages as **HAM** (likely legitimate) or **SPAM** (potentially unwanted or deceptive). It can also identify URLs and email addresses in a submitted message and display basic message indicators.

> **Try the live app:** [cyber-ai-juf7zcqbsbtmazsvezdjdm.streamlit.app](https://cyber-ai-juf7zcqbsbtmazsvezdjdm.streamlit.app/)

Cyber AI is an educational classification tool, not a security guarantee. It does not open links, check website reputation, or independently verify whether a message or URL is safe.

## Features

- Paste an SMS message or choose from sample messages.
- Classify a message as likely HAM or potential SPAM.
- Detect and display URLs and email addresses found in the message.
- Show basic indicators, including the number of detected URLs and email addresses.
- Use URL- and email-related features as part of the model input.
- Try the application in the browser or run it locally with Streamlit.

## Dataset

The model was developed using the [SMS Spam Collection dataset](https://archive.ics.uci.edu/dataset/228/sms+spam+collection) from the UCI Machine Learning Repository.

After duplicate messages were removed, the project dataset contained **5,169 messages**:

| Label | Messages |
|---|---:|
| HAM | 4,516 |
| SPAM | 653 |
| **Total** | **5,169** |

The original dataset contains 5,572 messages (4,825 HAM and 747 SPAM); 403 duplicate records were removed during preparation.

## How it works

The project workflow includes:

1. Explore and clean the SMS dataset, including removing duplicate records.
2. Normalize message text and replace detected URLs and email addresses with placeholders for text processing.
3. Extract message text and selected indicators, such as URL and email counts, shortened-URL presence, and IP-address presence in URLs.
4. Split the prepared data into training and test sets using stratified sampling.
5. Transform text into TF-IDF features and combine these with selected numerical features.
6. Train and compare Multinomial Naive Bayes, Logistic Regression, and Linear Support Vector Machine (Linear SVM) models.
7. Save the selected model as `messageguard_model.joblib` and load it in the Streamlit app for predictions.

The repository includes the training notebook (`Spam_Identifiaction_Model.ipynb`), Streamlit application (`app.py`), and trained model artifact (`messageguard_model.joblib`).

## Model evaluation

The models were evaluated on a held-out test set of 1,034 messages.

| Model | Accuracy | Spam precision | Spam recall | Spam F1-score |
|---|---:|---:|---:|---:|
| Linear SVM | 98.16% | 95.16% | 90.08% | 92.55% |
| Logistic Regression | 97.78% | 90.91% | 91.60% | 91.25% |
| Multinomial Naive Bayes | 96.23% | 100.00% | 70.23% | 82.51% |

Linear SVM was selected for the application because it achieved the highest accuracy, spam precision, and spam F1-score among the evaluated models. Logistic Regression had slightly higher spam recall.

These results describe performance on this particular dataset and test split. They do not guarantee equivalent performance on current or future SMS messages.

## Run locally

You will need Python and pip installed.

1. Clone this repository and open its directory:

   ```bash
   git clone https://github.com/meetdenisekeh-cloud/Cyber-AI.git
   cd Cyber-AI
   ```

2. (Optional) Create and activate a virtual environment.

3. Install the application dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the Streamlit app:

   ```bash
   streamlit run app.py
   ```

The trained model file, `messageguard_model.joblib`, must remain in the repository root so the app can load it.

## Technologies

- Python
- Streamlit
- Pandas
- Scikit-learn
- Joblib
- TF-IDF vectorization
- Jupyter Notebook

## Limitations and safety

- The model learns patterns from its training data; it does not understand intent and can make mistakes.
- A message classified as HAM may still be fraudulent, and a message classified as SPAM may be legitimate.
- The dataset may not represent modern spam techniques or every language and region.
- URL and email detection only identifies patterns in the message. The application does not visit links, check reputation, or verify a sender.
- Do not use the result as the only basis for deciding whether to click a link, reply, or share personal information. When in doubt, verify through a trusted channel.

## Future improvements

- Evaluate the classifier on larger and more recent SMS datasets.
- Add carefully sourced URL reputation or threat-intelligence checks.
- Explore screenshot-based message analysis using OCR.
- Provide an API or expanded web interface.
- Investigate additional approaches to text classification.

## Project links

- **Live app:** https://cyber-ai-juf7zcqbsbtmazsvezdjdm.streamlit.app/
- **Repository:** https://github.com/meetdenisekeh-cloud/Cyber-AI
- **Dataset:** https://archive.ics.uci.edu/dataset/228/sms+spam+collection
