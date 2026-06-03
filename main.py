from fastapi import FastAPI, Path, Body
from models import create_tables_and_db
from controllers import create_new_staff, get_all_staff, update_staff_detail, delete_staff
from data_schema import StaffDetails
from typing import Annotated


app = FastAPI()

# call function to create database and tables (if it doesnt already exist)
def main():
  create_tables_and_db()

if __name__ == "__main__":
  main()



@app.get("/")
def root():
  return {"message":"Hello World"}

# create new staff
@app.post("/new-staff")
def add_new_staff(staff:StaffDetails):
  result = create_new_staff(name=staff.name, branch=staff.branch, postion=staff.position, level=staff.level)
  if result:
    return {
      "message":"staff added successfully",
      "data":result
    }
  return {"message":"Something went wrong"}

# get all staffs
@app.get("/staff")
def all_staff():
  staff = get_all_staff()
  if staff:
    return {
      "message":"Staff Fetched Successfully",
      "data":staff    
      }

#update staff detail
@app.put("/staff/{id}")
def update_staff(id:Annotated[int, Path(title="Staff ID in DB")], name:Annotated[str, Body()], branch:Annotated[str, Body()]):
  result = update_staff_detail(id=id, name=name, branch=branch)
  if result:
    return {
      "msg":"Staff Detail Updated Successfully",
      "updated_data":result
    }
  return {"msg":"Unfortunately Something went wrong"}


@app.delete("/staff/{id}")
def delete_a_staff(id:Annotated[int, Path(title="staff ID", ge=0)]):
  result = delete_staff(id)
  if result:
    return {
      "msg":'user deleted',
      "data":result
    }
  return {"msg":'Error occured'}