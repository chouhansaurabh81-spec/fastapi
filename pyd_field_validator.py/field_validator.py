from pydantic import BaseModel, EmailStr, AnyUrl, field_validator , model_validator
from typing import List, Dict, Optional


class Patient(BaseModel):

    name: str
    age: int
    Email: EmailStr
    Linkedin_url: AnyUrl
    weight: float
    married: bool
    allergies: Optional[List[str]] = None
    contact_details: Dict[str, str]

    @field_validator('Email')
    @classmethod
    def email_validator(cls, value):

        valid_domains = ['hdfc.com', 'icic.com']

        domain_name = value.split('@')[-1]

        if domain_name not in valid_domains:
            raise ValueError('not in valid domain')

        return value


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
    'Email': 'abc@icic.com',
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