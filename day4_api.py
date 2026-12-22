import requests
import pandas as pd
url = "https://jsonplaceholder.typicode.com/todos"
response = requests.get(url)
print(response)
print(response.status_code)
data = response.json()
print(type(data))
print(data[0])
df = pd.DataFrame(data)
print(df.shape)
print(df.head())
print(df.isna().sum())
mask = (df["completed"]==True)
print(df[mask].shape)
finished_task = df.groupby("userId")["completed"].sum()
print(finished_task)
df.to_csv("todos_api.csv" ,index=False)