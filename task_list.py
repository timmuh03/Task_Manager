class task_item:
    def __init__(self, title, description, due_date):
        self.title = title
        self.description = description
        self.due_date = due_date
        self.completed = False
        #add unique id to each task
        self.id = None
      
      
EXIT = False
      
  
def show_menu():
    print('=== TASK MANAGER ===')
    print('1. Add Task')
    print('2. List Tasks')
    print('3. Complete Task')
    print('4. Delete Task')
    print('5. Exit')
    

def show_task_list(tasks):
    if not tasks:
        print('No tasks')
        return
    for i, item in enumerate(tasks, 1):
        if item.completed:
            print(strike_text(f'{i}. {item.title}'), ' [\u2714]')
        else:
            print(f'{i}. {item.title} [ ]')
        
        
def remove_task(tasks, option):
    removed_task = tasks.pop(option - 1)
    print(f'Removed: {removed_task.title}')
        

def create_task(tasks, new_task):
    id_list = []
    if not tasks:
        new_task.id = 1
    else:        
        for x in tasks:
            id_list.append(x.id)
        for y in range(len(tasks) + 1):
            if y + 1 in id_list:
                pass
            else:
                new_task.id = y + 1
                break
    tasks.append(new_task)
    
    
def complete_task(tasks, completed_task):
    tasks[completed_task - 1].completed = True
    print('Congratulations on completing the task!')
            
    
    
def input_validation_int(max_num):
    user_in = ''
    while not user_in.isnumeric() or not (1 <= int(user_in) <= max_num):
        user_in = input(f'Pick an option (1-{max_num}): ')
    return int(user_in)


def strike_text(text):
    return ''.join([c + '\u0336' for c in text])
    
    
task_list = []

while EXIT == False:
    show_menu()
    menu_in = input_validation_int(5)
        
    if menu_in == 1:
        item_title = input('Title of task: ')
        item_description = input('Give a short desctiption: ')
        item_due_date = input('When is the task due: ')
        new_task = task_item(title=item_title, description=item_description, due_date=item_due_date)
        create_task(task_list, new_task)
    elif menu_in == 2:
        show_task_list(task_list)
    elif menu_in == 3:
        show_task_list(task_list)
        if task_list:
            completed_task = input_validation_int(len(task_list))
            complete_task(task_list, completed_task)
        
    elif menu_in == 4:
        show_task_list(task_list)
        if task_list:
            delete_in = input_validation_int(len(task_list))
            remove_task(task_list, delete_in)
    elif menu_in == 5:
        EXIT = True
    