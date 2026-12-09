# 🌱 Automated Greenhouse: AI-Based Temperature Prediction System

## Project Overview

The Automated Greenhouse project explores how Artificial Intelligence and Machine Learning can contribute to smarter and more sustainable agricultural practices.

The project uses historical greenhouse environmental data to train a machine learning model that predicts future indoor temperatures. By forecasting temperature changes, the system aims to support better greenhouse monitoring and informed environmental management.

The project is motivated by the need for sustainable agricultural solutions, particularly for small-scale farmers facing challenges such as extreme temperatures, unpredictable rainfall and changing climatic conditions.

## 🎯 Objectives

- Analyse greenhouse environmental conditions using historical data.
- Develop a machine learning model to predict future indoor temperatures.
- Predict greenhouse temperature approximately 10 minutes ahead.
- Visualise environmental data and prediction results through an interactive dashboard.
- Explore how AI can support sustainable agriculture and improve agricultural decision-making.

## 📊 Dataset

The project uses the **Experimental Climate Dataset of an Agricultural Greenhouse Prototype**.

Dataset DOI: [10.17632/3dw54yhhcc.1](https://doi.org/10.17632/3dw54yhhcc.1)

The dataset contains environmental measurements collected from an agricultural greenhouse prototype in Biskra, Algeria.

The variables include:

| Variable   | Description                     |
| ---------- | ------------------------------- |
| Tin1, Tin2 | Indoor temperature measurements |
| Tout       | Outdoor temperature             |
| Hin1, Hin2 | Indoor humidity measurements    |
| Hout       | Outdoor humidity                |
| Irr        | Solar radiation                 |
| Wv         | Wind velocity                   |
| Rain       | Rainfall                        |

## 🤖 Machine Learning Approach

The project follows a machine learning workflow:

1. **Data collection:** Importing the greenhouse dataset.
2. **Data preprocessing:** Inspecting missing values, duplicate records and data quality.
3. **Data analysis:** Exploring environmental variables and their relationships.
4. **Feature preparation:** Preparing historical measurements to predict future temperature.
5. **Model training:** Training a machine learning model using historical greenhouse data.
6. **Model evaluation:** Evaluating prediction performance using MAE, RMSE and R².
7. **Prediction:** Generating a temperature forecast 10 minutes into the future.
8. **Visualisation:** Displaying results through an interactive Streamlit dashboard.

## 📈 Model Performance

The model was evaluated using the following metrics:

| Evaluation Metric              |   Result |
| ------------------------------ | -------: |
| Mean Absolute Error (MAE)      | 0.4377°C |
| Root Mean Squared Error (RMSE) | 0.6412°C |
| R² Score                       |   0.9945 |

A baseline model was also evaluated for comparison.

| Metric | Baseline | Trained Model |
| ------ | -------: | ------------: |
| MAE    |  0.68665 |        0.4377 |
| RMSE   |  1.17835 |        0.6412 |
| R²     |  0.98126 |        0.9945 |

The trained model achieved lower prediction errors and a higher R² score than the baseline on the evaluation data.

*Note: These results reflect performance on the available experimental dataset and do not establish performance in a live commercial greenhouse.*

## 🖥️ Interactive Dashboard

The project includes a Streamlit dashboard that presents temperature predictions and greenhouse monitoring information.

The dashboard provides a visual interface for exploring the model's outputs and understanding greenhouse temperature conditions.

## 🛠️ Technologies Used

- **Python** – Main programming language.
- **Pandas** – Data manipulation and analysis.
- **Matplotlib** – Data visualisation.
- **Scikit-learn** – Machine learning.
- **Streamlit** – Interactive dashboard development.
- **Pickle** – Saving and loading the trained model.
- **VS Code** – Development and experimentation.

## 📁 Project Structure

```text
AutomatedGreenhouse/
│
├── data/
│   └── greenhouse.xlsx
│
├── analysis.py
├── predict.py
├── main.py
├── app.py
├── greenhouse_model.pkl
│
├── .streamlit/
│   └── config.toml
│
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Vimbyyy/AutomatedGreenhouse.git
```

### 2. Navigate into the project directory

```bash
cd AutomatedGreenhouse
```

### 3. Install the required libraries

```bash
pip install pandas numpy matplotlib scikit-learn streamlit openpyxl
```

### 4. Run the application

```bash
python -m streamlit run app.py
```

### 5. Open the dashboard

Streamlit will provide a local URL, usually:

```text
http://localhost:8501
```

## 🌍 Project Significance

This project explores the potential of Artificial Intelligence in addressing agricultural challenges and contributing towards **United Nations Sustainable Development Goal 2: Zero Hunger**.

By investigating predictive environmental monitoring, the project takes a step towards exploring how technology can support more efficient agricultural practices, climate resilience and sustainable food production.

## 🚀 Future Improvements

Potential future developments include:

- Integrating real-time environmental sensors.
- Expanding the dataset to include different greenhouse environments and seasons.
- Developing automated temperature and humidity control.
- Exploring water conservation and recycling mechanisms.
- Investigating applications for small-scale farmers in Zimbabwe and other regions facing climate-related agricultural challenges.

## 👩‍💻 Author

**Vimbai Chiwayu**

BSc Honours in Artificial Intelligence&#x20;

Third year student&#x20;

GitHub: [@Vimbyyy](https://github.com/Vimbyyy)

---

*Building intelligent solutions for a more sustainable agricultural future.* 🌱
