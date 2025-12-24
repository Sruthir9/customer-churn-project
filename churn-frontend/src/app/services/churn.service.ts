import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

@Injectable({
  providedIn: 'root'
})
export class ChurnService {

  private apiUrl = 'http://127.0.0.1:8000/predict';

  constructor(private http: HttpClient) {}

  predictChurn(formData: any,cust: string): Observable<any> {
    const url = `${this.apiUrl}?customer_id=${cust}`;
    return this.http.post(url, formData);
  }
}
