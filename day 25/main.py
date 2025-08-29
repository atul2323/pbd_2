import csv

with open("weather_data - Sheet1.csv") as file:
    x=csv.reader(file)
    #print(x)
    temperatures=[]
    for row in x:
        #print(row)
        if row[1] !="temp":
            temperatures.append(int(row[1]))

    print(temperatures)
import pandas
data=pandas.read_csv("weather_data - Sheet1.csv")
print(data["temp"])
data_dic=data.to_dict()
print(data_dic)

temp_list=data["temp"]
n=sum(temp_list)/len(temp_list)
print(n)

average=data["temp"].mean()
print(average)

maxy=data["temp"].max()
print(maxy)

t=data[data.temp==maxy]
print(t)

monday = data[data.day == "Monday"]
print(monday.temp)
monday_temp = monday.temp[0]
monday_tem=monday_temp*9/5+32
print(monday_tem)



beta_dic={"atul":["boss","champion","king"],"marks":[100,100,100]}
beta=pandas.DataFrame(beta_dic)
beta.to_csv("beta.csv")