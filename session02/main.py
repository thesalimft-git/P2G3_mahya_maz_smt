# Tasks = [
#     {'title': 'buy food', 'status': 'pending'},
#     {'title': 'call mom', 'status': 'deleted'},
#     {'title': 'post packet', 'status': 'completed'},
# ]

from data_manager import DataManager

dm = DataManager()

Tasks = dm.read_file()
if not Tasks:
    Tasks = []


def show_menu():
    print('\n\n\n----------------------------')
    print('1- view task')
    print('2- add task')
    print('3- complete task')
    print('4- delete task')
    print('5- exit')

def add_task():
    task = input('task: ')
    Tasks.append({
        'title': task,
        'status': 'pending'
    })


# 0 - buy food 
# 2 - post packet (completed)
def view_tasks():
    for index, task in enumerate(Tasks):
        if task['status'] != 'deleted':
            print(index, '-', task['title'], task['status'])

    
    

def complete_task():
    view_tasks()
    task_id = int(input('which task to complete: '))
    
    if task_id >= 0 and task_id < len(Tasks):
        Tasks[task_id]['status'] = 'completed'
    else:
        print('id is not valid')

def delete_task():
    view_tasks()
    task_id = int(input('which task to delete: '))
    
    if task_id >= 0 and task_id < len(Tasks):
        Tasks[task_id]['status'] = 'deleted'
    else:
        print('id is not valid')

def main():
    with open('data.json', 'w') as f:
        while True:
            
            show_menu()
            command = input('what you want to do: ')
            match command:
                case '1':
                    view_tasks()
                case '2':
                    add_task()
                case '3':
                    complete_task()
                case '4':
                    delete_task()
                case '5':
                    dm.write_file(Tasks)
                    break
                case _:
                    print('invalid input')
                
            
main()





