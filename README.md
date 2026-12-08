# Kullanici-Yorumlari-Projesi

 
Automatic Extraction of Quality and System Requirements from User Reviews

Mobile app stores contain thousands of user reviews full of valuable feedback about how an application should be improved. Reading them one by one is practically impossible for a development team. This project automatically collects user reviews, cleans them, classifies them into meaningful categories, and turns them into insights a software team can act on directly.

Overview

The project is a pipeline that converts raw, noisy app-store reviews into structured data about quality and system needs. Each review is assigned to one of the following categories:

Category	Description
Speed / Performance	Slowness, lag, battery or resource usage
Security	Privacy, account safety, data protection concerns
Usability	Interface, ease of use, navigation problems
Stability	Crashes, bugs, freezes, connection failures
Feature Request	Missing functionality users would like to see

The results are meant to be summarized as charts and lists, so the team can quickly see which topics users complain about the most and which features they want.

Pipeline
Data collection: User reviews of the target application are scraped automatically from the app store.
Data storage: The collected reviews are saved into a structured dataset.
Data cleaning: Irrelevant, duplicate, empty, and low-quality content is removed. The dataset was reduced from roughly 3,000 reviews to 1,884 clean reviews.
AI-assisted labeling: An AI model assigns each review to one of the categories above, producing the final labeled dataset.
Machine learning: A logistic regression classifier is trained on the labeled data to categorize reviews automatically.
Reporting: Category distributions and example reviews are summarized as charts and lists for the software team.
Tech Stack
Python for scraping, data processing, and modeling
pandas for data cleaning and manipulation
scikit-learn for logistic regression
An AI language model for review labeling
Getting Started
bash
# Clone the repository
git clone <your-repo-url>
cd <your-repo-name>

# Install dependencies
pip install -r requirements.txt

Then run the scripts in pipeline order: collection, cleaning, labeling, and model training.

Results

The final labeled dataset and model performance metrics (accuracy, precision, recall, confusion matrix) will be added here once training is complete.

Team

Developed as a university course project by a two-person team:

Data pipeline: review collection, cleaning, and dataset preparation
Machine learning: model training and evaluation
License

This project is for educational purposes.
