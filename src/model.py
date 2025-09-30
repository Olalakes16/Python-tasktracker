# here ,we import date from the datetime library
class Task :
    def __init__(self, id: int, description: str, details:str, priority: str, due_date:str= "NONE", status:str="Pending", archived:bool=False):
        self.id = id
        self.description= description
        self.due_date = due_date
        self.details = details
        self.priority = priority
        self.status = status
        self.archived = archived
    