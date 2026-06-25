def insert_patient_data(name : str , age : int):
    if type(name) == str and type(age) == int:
        print(name)
        print(age)
        print('inserted into DB')
    else:
        raise TypeError('incorrect data type')

insert_patient_data('saurabh' , 21)