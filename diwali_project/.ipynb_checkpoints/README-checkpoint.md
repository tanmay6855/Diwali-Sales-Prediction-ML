# 🪔 Diwali Sale Prediction — Project Files

## Files in this project

| File | Purpose |
|------|---------|
| `1_create_dataset.py`  | Generates and saves diwali_data.csv |
| `2_preprocess.py`      | Cleans data and encodes categories |
| `3_train_model.py`     | Trains Linear Regression and saves model.pkl |
| `4_visualize.py`       | Creates 3 bar charts, saves diwali_charts.png |
| `5_predict.py`         | Predicts for new customers |
| `app.py`               | Streamlit web app |
| `Diwali_Sale_Prediction.ipynb` | **ALL-IN-ONE Jupyter Notebook** |

---

## How to run

### Option A: Jupyter Notebook (recommended for beginners)
```bash
pip install jupyter pandas numpy matplotlib seaborn scikit-learn
jupyter notebook Diwali_Sale_Prediction.ipynb
```
Run each cell with **Shift + Enter**

### Option B: Run Python files in order
```bash
pip install pandas numpy matplotlib scikit-learn
python 1_create_dataset.py
python 2_preprocess.py
python 3_train_model.py
python 4_visualize.py
python 5_predict.py
```

### Option C: Streamlit web app
```bash
pip install streamlit pandas scikit-learn
streamlit run app.py
```
Opens in browser at http://localhost:8501
