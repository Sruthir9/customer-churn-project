import { Component, OnInit } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import {DatePipe, DecimalPipe, NgForOf} from '@angular/common';

@Component({
  selector: 'churn-history',
  imports: [
    DatePipe,
    DecimalPipe,
    NgForOf
  ],
  templateUrl: './churn-history.component.html'
})
export class ChurnHistoryComponent implements OnInit {
  history: any[] = [];

  constructor(private http: HttpClient) {}

  ngOnInit() {
    this.loadHistory();
  }

  loadHistory() {
    this.http.get<any[]>('http://localhost:8000/churn_history').subscribe({
      next: (res) => this.history = res,
      error: (err) => console.error('Error fetching history', err)
    });
  }
}
