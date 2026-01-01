import pandas as pd

#Pandas Series
s = pd.Series([10, 20, 30, 40])
print(s)

#DataFrame
data = {
    'Name': ["Harsh","Bhavya","Tilak"],
    'age' : [21,21,20],
    'city' : ["khambhat","modasa","anand"]
}
print(pd.DataFrame(data))

