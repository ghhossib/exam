from Models.tasks import Task
from Connection.Connection import connect
class tasksController:
    # @classmethod
    # def add(cls, task_text):
    #     # Создаем таблицу перед использованием
    #     db = connect()
    #     db.create_tables([Task])
    #
    #     Task.create(task=task_text, completed=True)
    @classmethod
    def add(cls, task):
        Task.create(task=task)
    @classmethod
    def get(cls):
        return Task.select()
    @classmethod
    def delete(cls,id):
        Task.delete().where(Task.id == id).execute()
    @classmethod
    def update(cls, id, **filds):
        for key, value in filds.items():
            Task.update({key: value}).where(Task.id == id).execute()
if __name__ == '__main__':

 pass