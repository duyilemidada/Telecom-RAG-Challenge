import pandas as pd
import json
# im looking at the questions in test.csv and your question and D1 - D2  and you assume technical understanding which i already said i lack and want to work on , the point is to learn so i dont get confused but im getting the confused and not the learning 


df = pd.read_csv("./Test.csv")

options_column = df["options"]
df["input_prompt"] = df["question"] 



item_dict =  options_column.apply(json.loads)  # so we get each item out of the column and turn to dict, so its not saving each dict to item_dict variable its still the entire column but in dict now 

def check_answer_colum(d):
  if not d:# will this check if the parameter exists or if its empty im assuming it empty 
    return "TRUE"
  else :
    return "A"

df["answer"]= item_dict.apply(check_answer_colum)# it will work even tho im not passsing any parameter,so anwer_value now as value of either TRUE OR A for every dict in the column if it exist  or not so answer value is just what  now or am i on the wrong path 

df[["ID", "input_prompt", "answer"]].to_csv("submission.csv", index=False)


out = pd.read_csv("submission.csv")
print(out.shape)          # expect (100, 3)
print(out.isna().sum())   # expect 0 missing in every column