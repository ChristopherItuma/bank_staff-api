from sqlmodel import Session, select, and_
from models import Staff
from db import engine


#add staff

def create_new_staff(name, branch, postion, level):
  new_staff = Staff(name=name, branch=branch, postion=postion, level=level)

  with Session(engine) as session:
    session.add(new_staff)
    session.commit()
    session.refresh(new_staff)
    return new_staff

# select all staff
def get_all_staff():
  with Session(engine) as session:
    staff = select(Staff)
    result = session.exec(staff)
    return result.all()

#update a staff detail after transfer to a different branch
def update_staff_detail(id, name, branch):
  with Session(engine) as session:
    statement = select(Staff).where(and_(Staff.id == id, Staff.name == name))
    runner = session.exec(statement)
    result = runner.one()

    result.branch = branch
    session.add(result)
    session.commit()
    session.refresh(result)

    return result

# delete a staff with their id (sacking a staff)

def delete_staff(id):
  with Session(engine) as session:
    statement = select(Staff).where(Staff.id == id)
    runner = session.exec(statement)
    staff = runner.first()
    
    if staff:
      session.delete(staff)
      session.commit()
    if (staff is None):
      return "Staff Deleted Successfully"
    return staff
