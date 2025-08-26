def test(list):
    result={}
    for item in list:
        result[item[0]]=item[1:]
    return result

students=[[1,'Aditya','viii'],[2,'Adrija','i'],[3,'Talha','viii']]

print("Original list of lists: ",students)
print("Converted lists to a dictionary: ",test(students))