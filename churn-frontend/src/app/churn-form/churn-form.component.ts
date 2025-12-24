import { Component } from '@angular/core';
import { ChurnService } from '../services/churn.service';
import {FormsModule} from '@angular/forms';
import {DecimalPipe, NgForOf, NgIf} from '@angular/common';

@Component({
  selector: 'churn-form',
  templateUrl: './churn-form.component.html',
  imports: [
    FormsModule,
    NgForOf,
    DecimalPipe,
    NgIf
  ],
  styleUrls: ['./churn-form.component.css']
})
export class ChurnFormComponent {

  formData: any = {
    "Count": "",
    "Gender": "",
    "Senior Citizen": "",
    "Partner": "",
    "Dependents": "",
    "Tenure Months": "",
    "Phone Service": "",
    "Multiple Lines": "",
    "Online Security": "",
    "Online Backup": "",
    "Device Protection": "",
    "Tech Support": "",
    "Streaming TV": "",
    "Streaming Movies": "",
    "Paperless Billing": "",
    "Monthly Charges": "",
    "Total Charges": "",
    "Contract": "",
    "Payment Method": "",
    "Internet Service": ""
  };

  customerId: any=null;
  result: any = null;

  constructor(private churnService: ChurnService) {}

  objectKeys(obj: any): string[] {
    return Object.keys(obj);
  }

  submitForm() {
    this.churnService.predictChurn(this.formData,this.customerId).subscribe({
      next: (res) =>{
        console.log('response',res);
        this.result = res;
      },
      error: (err) => console.error('Error:', err)
    });
  }

}
