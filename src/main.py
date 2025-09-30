import storage
import tabulate
import textwrap
from datetime import datetime, timedelta

def add_task():
    """ Interacts with the user and adds a new task entry into the database based on the input"""
    for i in range(3): #Give them 3 chances
        task = str(input("Enter task name (compulsory): "))
        details = str(input("Enter more  details about the task. Not more than 300 characters.")).lower()
        if task == "" or details == "" or len(details) > 300:
            print("Invalid input for task or detail. Ensure detail is less than 300 words.")
            print(f"You have {2-i} attempts left. start again..\n")
            continue
        priority = str(input("Priority (low, mid, high)# ")).lower()
        if priority not in ['low', 'mid', 'high']:
            print("Invalid priority entry, use either low, mid or high")
            print(f"You have {2 - i} attempts left. start again..\n")
            continue
        due_date = input("When will the task be due? Enter date like this: DD/MM/YYYY. \n And if it's today, enter today's date: ")
        try:
            due_date = datetime.strptime(due_date, "%d/%m/%Y") # Convert string to datetime object
            if due_date <= datetime.now() - timedelta(days=1): # Do not allow past days to be set as due dates
                print("You cannot use a date in the past!!")
                print(f"You have {2 - i} attempts left. start again..\n")
                continue
        except ValueError:
            print("Incorrect date format, use (dd/mm/yyyy)")
            print(f"You have {2 - i} attempts left. start again..\n")
            continue
        try:
            # Persist task to the database
            storage.add_task(task, details, priority, due_date.isoformat())
            print("Task added successfully.")
            return 1
        except Exception as e:
            print(e)
            return 0

def mark_done():
    """Marks a task as completed"""
    id = int(input("Enter task ID mark as done: "))
    status = "Done"
    storage.mark_done(id, status)
    print("Task marked as done successfully.")

def delete_task():
    """Deletes a task from the database"""
    id = int(input("Enter task ID to delete a task: "))
    storage.delete_task(id)
    print("Task deleted successfully.")

def filter_by_status_or_priority():
    status = input("Enter status to filter by (Pending, Done) or leave it blank: ").strip()
    priority = input("Enter priority to filter by (low, mid, high) or leave  it blank: ").strip()
    tasks = storage.filter_tasks(status=status if status else None, priority=priority if priority else None)
    return tasks

def get_archived_tasks():
    tasks = storage.get_tasks(archived=True)
    return tasks

  # used to sort tasks either by  due_date or priority
def sort_by_due_date_and_or_priority():
    due_date = input("Sort by how urgent the task is (due date)? Enter 1 if yes, or 0 otherwise: \n")
    priority = input("Sort by level of priority? Enter 1 if yes, or 0 otherwise: ")
    
    tasks = storage.sort_tasks_and_or_priority(due_date=due_date, priority=priority)
    return tasks

def print_tasks(tasks):
    table = []
    for t in tasks:
        wrapped_details = "\n".join(textwrap.wrap(t.details, width=30))  # Wrap at 30 chars
        table.append([
            t.id,
            t.description,
            wrapped_details,
            t.priority,
            t.due_date,
            t.status,
            "Yes" if t.archived else "No"
        ])
    headers = ["ID", "Description", "Details", "Priority", "Due Date", "Status", "Archived"]
    print(tabulate.tabulate(table, headers, tablefmt="grid"))

def home():
    flag = True
    tasks = storage.get_tasks()
    if tasks:
        print_tasks(tasks)
    else:
        print("No tasks here yet")

    while flag:
        # Present users with menu for operations
        print("Actions: ")
        print("1. Add Task \n2. Mark Done \n3. Delete Task \n4. Filter by Status or priority \n5. Get archived tasks \n6. Sort by due date and or priority \n7. Exit ")
        ans = input("What action do you want to perform? Enter the corresponding number: ")

        if len(ans) != 1 or not ans.isdigit():
            print("Invalid input, try again...")
            continue
        else:
            ans = int(ans)
        if ans == 1:
            worked = add_task()
            if worked:
                print("I no throw error") # debug
                tasks = storage.get_tasks()
                print_tasks(tasks)
        elif ans == 2:
            mark_done()
            tasks = storage.get_tasks()
            print_tasks(tasks)
        elif ans == 3:
            delete_task()
            tasks = storage.get_tasks()
            print_tasks(tasks)
        elif ans == 4:
            tasks = filter_by_status_or_priority()
            if not tasks:
                print("No tasks found with the given criteria.")
            else:
                print_tasks(tasks)
        elif ans == 5:
            tasks = get_archived_tasks()
            if not tasks:
                print("No tasks currently in the archive.")
            else:
                print_tasks(tasks)
        elif ans == 6:
            tasks = sort_by_due_date_and_or_priority()
            print_tasks(tasks)
        elif ans == 7:
            print("it's time to work")
            flag = False
            break
        else:
            print("Invalid action!")
    return None
           

def main():
    storage.init_db()
    storage.archive_old_tasks()
    print("Hello, they say in my village, any man that fails to plan, plans to fail. what are we doing today:")
    print("Here are your current tasks:")
    home()     
    exit()
    
main()
