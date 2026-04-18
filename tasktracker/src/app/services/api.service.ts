import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

@Injectable({ providedIn: 'root' })
export class ApiService {
  private baseUrl = 'http://127.0.0.1:8000/api';

  constructor(private http: HttpClient) {}

  login(credentials: any): Observable<any> {
    return this.http.post('http://127.0.0.1:8000/api/login/', credentials);
  }

  getTasks(): Observable<any[]> {
    return this.http.get<any[]>(`${this.baseUrl}/tasks/`);
  }

  createTask(task: any): Observable<any> {
    return this.http.post(`${this.baseUrl}/tasks/`, task);
  }

  deleteTask(id: number): Observable<any> {
    return this.http.delete(`${this.baseUrl}/tasks/${id}/`);
  }

  updateTask(id: number, taskData: any): Observable<any> {
    return this.http.put(`${this.baseUrl}/tasks/${id}/`, taskData);
  }

  getTaskById(id: number): Observable<any> {
    return this.http.get(`${this.baseUrl}/tasks/${id}/`);
  }
}