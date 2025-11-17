## **Щоб запустити:**
uvicorn main:app --reload
## **Щоб натренувати модель:**
POST /train-model
## **Щоб зробити передбачення:**
POST /predict + json peyload
приклад peyload:
{
  "Gender": 0,
  "Ever_Married": 0,
  "Age": 0.056,
  "Graduated": 0,
  "Profession": 0.47,
  "Work_Experience": 0.13,
  "Spending_Score": 0,
  "Family_Size": 0.375,
  "Var_1": 0.5
}

## **BD діаграма**
  <img src="https://github.com/Oleksandr-Na-no/FastAPI_Random_forest/blob/main/bd_diagram.png" width="600" />
  
  https://github.com/Oleksandr-Na-no/FastAPI_Random_forest/blob/main/bd_diagram.png
