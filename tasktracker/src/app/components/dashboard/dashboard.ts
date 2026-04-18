import { Component, OnInit } from '@angular/core';
import { ApiService } from '../../services/api.service';
import { Router } from '@angular/router';
import { FormsModule } from '@angular/forms';
import { CommonModule } from '@angular/common'; // Добавил для работы стилей и фильтров

@Component({
  selector: 'app-dashboard',
  standalone: true,
  imports: [FormsModule, CommonModule],
  templateUrl: './dashboard.html',
  styleUrl: './dashboard.css'
})
export class DashboardComponent implements OnInit {
  tasks: any[] = [];
  
  newTaskTitle: string = '';
  newTaskDesc: string = '';
  
  searchText: string = '';
  statusFilter: string = 'all';

  constructor(private api: ApiService, private router: Router) {}

  ngOnInit() { 
    this.loadTasks(); 
  }

  get filteredTasks() {
    return this.tasks.filter(task => {
      const matchesSearch = task.title.toLowerCase().includes(this.searchText.toLowerCase());
      const matchesStatus = this.statusFilter === 'all' || task.status === this.statusFilter;
      return matchesSearch && matchesStatus;
    });
  }

  loadTasks() {
    this.api.getTasks().subscribe({
      next: (data) => this.tasks = data,
      error: (err) => console.error('Ошибка при загрузке задач:', err)
    });
  }

  addTask() {
    if (!this.newTaskTitle.trim()) {
      alert('Введите название задачи');
      return;
    }

    // Создаем объект задачи с ID проекта
    const taskData = { 
      title: this.newTaskTitle, 
      description: this.newTaskDesc,
      status: 'todo',
      project: 1 // <--- Тот самый ID проекта из админки Django
    };

    this.api.createTask(taskData).subscribe({
      next: () => {
        this.loadTasks(); // Обновляем список
        this.newTaskTitle = ''; // Очищаем заголовок
        this.newTaskDesc = '';  // Очищаем описание
      },
      error: (err) => {
        console.error('Ошибка 400? Проверь вкладку Network в F12:', err.error);
      }
    });
  }

  deleteTask(id: number) {
    if (confirm('Удалить эту задачу?')) {
      this.api.deleteTask(id).subscribe(() => this.loadTasks());
    }
  }

  updateTaskStatus(task: any) {
    const newStatus = task.status === 'done' ? 'todo' : 'done';
    // Отправляем ID проекта обратно, чтобы Django не ругался при обновлении
    const updatedData = { 
      ...task, 
      status: newStatus,
      project: task.project // сохраняем текущий проект
    };

    this.api.updateTask(task.id, updatedData).subscribe(() => {
      this.loadTasks();
    });
  }

  logout() {
    localStorage.removeItem('access_token');
    this.router.navigate(['/login']);
  }
}