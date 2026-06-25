from pydantic import BaseModel, EmailStr, AnyUrl , Field
from typing import List, Dict, Optional , Annotated


class Patient(BaseModel):

    name: Annotated[str , Field(max_length=50 , title='name of patient' , description='given name less than 50 chars' , examples=['saurabh','yash'])]
    age: int = Field(gt=0 , lt=120)
    Email: EmailStr
    Linkedin_url: AnyUrl
    weight: Annotated[float , Field(gt=0 , strict=True)]
    married: Annotated[bool , Field(default=None , description= 'married or not')]
    allergies:Annotated[Optional[List[str]] , Field(default= None , max_length=5)]
    contact_details: Dict[str, str]


def insert_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.Email)
    print(patient.Linkedin_url)
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)

    print('inserted into DB')

patient_info = {
    'name': 'saurabh',
    'age': 21,
    'Email': 'abc@gmail.com',
    'Linkedin_url': 'https://linkedin.com/143',
    'weight': 74.5,
    'married': False,
    'contact_details': {
        'email': 'abc@gmail.com',
        'phone': '9893517247'
    }
}

patient1 = Patient(**patient_info)

insert_patient_data(patient1)


def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)

    print('updated')


patient_info = {
    'name': 'saurabh',
    'age': 21,
    'Email': 'abc@gmail.com',
    'Linkedin_url': 'https://linkedin.com/143',
    'weight': 74.5,
    'married': False,
    'allergies': ['pollen', 'dust'],
    'contact_details': {
        'phone': '9893517247'
    }
}

patient1 = Patient(**patient_info)

update_patient_data(patient1)