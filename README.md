Щоб запустити:
uvicorn main:app --reload
щоб натринувати модель:
POST /train-model
щоб зробити передбачення:
POST /predict 
+ json peyload
приклад:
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
