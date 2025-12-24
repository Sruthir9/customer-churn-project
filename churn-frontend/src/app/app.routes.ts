import { Routes } from '@angular/router';

import { ChurnHistoryComponent } from './churn-history/churn-history.component';
import {ChurnFormComponent} from './churn-form/churn-form.component';

export const routes = [
  { path: '', component: ChurnFormComponent },
  { path: 'history', component: ChurnHistoryComponent }
];
