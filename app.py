from flask import Flask, render_template, request, redirect
from Controllers.tasksController import tasksController
app = Flask(__name__)
@app.route('/',methods=['POST','GET'])
def index():
    tasks = tasksController.get()
    if request.method == 'POST':
        task = request.form.get('task')
        tasksController.add(task)
        return redirect('/')
    return render_template('index.html', tasks=tasks)

@app.route('/update/<int:id>', methods=['GET','POST'])
def update_task(id):
        title = "Редактировать заметку"
        task = tasksController.get()
        if request.method == 'POST':
             # получаем значения введеное в поле формы по имени fullname
            task = request.form.get('task')
            # передаю значения полей в метод обновления
            tasksController.update(id,task=task)
            # Возращение пользователя обратно после заполнения
            return redirect('/')
        return render_template('update_task.html',title=title,task=task)

@app.route('/task/delete/<int:id>' )
def delete_task(id):
    tasksController.delete(id)
    return redirect('/')
if __name__ == '__main__':
    app.run(debug=True)