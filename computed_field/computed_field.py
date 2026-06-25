from pydantic import BaseModel, EmailStr, AnyUrl, field_validator , model_validator , computed_field
from typing import List, Dict, Optional


class Patient(BaseModel):

    name: str
    age: int
    Email: EmailStr
    Linkedin_url: AnyUrl
    weight: float
    height: float
    married: bool
    allergies: Optional[List[str]] = None
    contact_details: Dict[str, str]


    @computed_field
    @property
    def calculate_bmi(self)->float:
        bmi = round(self.weight/(self.height**2),2)
        return bmi


def insert_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.Email)
    print(patient.Linkedin_url)
    print(patient.weight)
    print(patient.height)
    print('BMI' , patient.calculate_bmi)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)

    print('inserted into DB')


patient_info = {
    'name': 'saurabh',
    'age': 21,
    'Email': 'abc@icic.com',
    'Linkedin_url': 'https://linkedin.com/143',
    'weight': 74.5,
    'height': 1.7,  
    'married': False,
    'contact_details': {
        'email': 'abc@gmail.com',
        'phone': '9893517247'
    }
}

patient1 = Patient(**patient_info)

insert_patient_data(patient1)