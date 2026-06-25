from pydantic import BaseModel


class Address(BaseModel):

    city: str
    state: str
    pinCode: str


class Patient(BaseModel):

    name: str
    gender: str
    age: int
    address: Address


address_dict = {
    'city': 'gurgaon',
    'state': 'haryana',
    'pinCode': '122001'
}

address1 = Address(**address_dict)

patient_dict = {
    'name': 'saurabh',
    'gender': 'male',
    'age': 21,
    'address': address1
}

patient1 = Patient(**patient_dict)

print(patient1)

print(patient1.address.city)