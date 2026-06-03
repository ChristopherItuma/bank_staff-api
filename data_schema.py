from pydantic import BaseModel, Field
from enum import Enum
# position
class Position(str, Enum):
  manager="manager"
  banker="banker"
  auditor="auditor"
  cleaner="cleaner"
  security="security"

class Level(int, Enum):
  one=1
  two=2
  three=3
  four=4
  five=5

# BaseModel
class StaffDetails(BaseModel):
  name:str
  branch:str
  position:Position
  level:Level | None = Field(default=None)
  