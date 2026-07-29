#file_obj = open("sample.txt", 'w')
#string = """Hi hello
#This is harshitha
#Todat's Topic is FileHandling"""
#file_obj.write(string)
#file.obj.close()

## opening file in write mode
#file_obj = open("sample.txt", 'w')
#string_list= ["Welcom to File Handling","This"]
#file_obj.writelines(string_list)
#file.obj.close()

## operating file in read mode
try:
    file_obj = open("test.txt", 'w')
    data = file_obj.read()
    print(data)
except Exception as e:
    print(f"Something wrong:{e}")
finally:
    file_obj.close()