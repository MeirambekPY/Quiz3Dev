import { Component } from '@angular/core';
import { ApiService } from '../../services/api.service';
import { Router } from '@angular/router';
import { FormsModule } from '@angular/forms';

@Component({
  selector: 'app-login',
  standalone: true,
  imports: [FormsModule],
  templateUrl: './login.html',
  styleUrl: './login.css'
})
export class LoginComponent {
  loginData = { username: '', password: '' };
  errorMsg = '';

  constructor(private api: ApiService, private router: Router) {}

  onLogin() {
    this.api.login(this.loginData).subscribe({
      next: (res: any) => {
        localStorage.setItem('access_token', res.access);
        this.router.navigate(['/dashboard']);
      },
      error: () => this.errorMsg = 'Неверный логин или пароль'
    });
  }
}