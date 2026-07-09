import { createRouter, createWebHistory } from 'vue-router'

// --- Explicit Top-Level Component Imports ---

// 1. Authentication
import LoginView from '../views/LoginView.vue'
import SignupView from '../views/SignupView.vue'

// 2. Dashboards
import AdminDashboardView from '../views/AdminDashboardView.vue'
import CompanyDashboardView from '../views/CompanyDashboardView.vue'
import StudentDashboardView from '../views/StudentDashboardView.vue'

// 3. Admin Views
import AdminCompaniesView from '../views/AdminCompaniesView.vue'
import AdminManageDrivesView from '../views/AdminManageDrivesView.vue'
import AdminManageStudentsView from '../views/AdminManageStudentsView.vue'
import AdminSummaryView from '../views/AdminSummaryView.vue'
import AdminViewApplications from '../views/AdminViewApplications.vue'

// 4. Company Views
import CreateDriveView from '../views/CreateDriveView.vue'
import CompanyApplicantsView from '../views/CompanyApplicantsView.vue'
import CompanyProfileView from '../views/CompanyProfileView.vue'
import CompanyEditDriveView from '../views/CompanyEditDriveView.vue'

// 5. Student Views
import StudentProfileView from '../views/StudentProfileView.vue'
import StudentDriveDetailsView from '../views/StudentDriveDetailsView.vue'
import StudentApplicationHistoryView from '../views/StudentApplicationHistoryView.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'Home',
      redirect: () => {
        const role = localStorage.getItem('user_role');
        if (role === 'Admin') return { name: 'AdminDashboard' };
        if (role === 'Company') return { name: 'CompanyDashboard' };
        if (role === 'Student') return { name: 'StudentDashboard' };
        return { name: 'Login' };
      }
    },
    // --- Authorization ---
    { path: '/login', name: 'Login', component: LoginView, meta: { requiresAuth: false } },
    { path: '/signup', name: 'Signup', component: SignupView, meta: { requiresAuth: false } },

    // --- Admin Routes ---
    { path: '/admin/dashboard', name: 'AdminDashboard', component: AdminDashboardView, meta: { requiresAuth: true, role: 'Admin' } },
    { path: '/admin/companies', name: 'AdminCompanies', component: AdminCompaniesView, meta: { requiresAuth: true, role: 'Admin' } },
    { path: '/admin/drives', name: 'AdminManageDrives', component: AdminManageDrivesView, meta: { requiresAuth: true, role: 'Admin' } },
    { path: '/admin/students', name: 'AdminManageStudents', component: AdminManageStudentsView, meta: { requiresAuth: true, role: 'Admin' } },
    { path: '/admin/summary', name: 'AdminSummary', component: AdminSummaryView, meta: { requiresAuth: true, role: 'Admin' } },
    { path: '/admin/drives/:id/applications', name: 'AdminViewApplications', component: AdminViewApplications, meta: { requiresAuth: true, role: 'Admin' } },
    // --- Company Routes ---
    { path: '/company/dashboard', name: 'CompanyDashboard', component: CompanyDashboardView, meta: { requiresAuth: true, role: 'Company' } },
    { path: '/company/profile', name: 'CompanyProfile', component: CompanyProfileView, meta: { requiresAuth: true, role: 'Company' } },
    { path: '/company/create-drive', name: 'CreateDrive', component: CreateDriveView, meta: { requiresAuth: true, role: 'Company' } },
    { path: '/company/edit-drive/:id', name: 'CompanyEditDrive', component: CompanyEditDriveView, meta: { requiresAuth: true, role: 'Company' } },
    { path: '/company/drive/:id/applicants', name: 'CompanyApplicants', component: CompanyApplicantsView, meta: { requiresAuth: true, role: 'Company' } },
    
    
    // --- Student Routes ---
    { path: '/student/dashboard', name: 'StudentDashboard', component: StudentDashboardView, meta: { requiresAuth: true, role: 'Student' } },
    { path: '/student/profile', name: 'StudentProfile', component: StudentProfileView, meta: { requiresAuth: true, role: 'Student' } },
    { path: '/student/drive/:id', name: 'StudentDriveDetails', component: StudentDriveDetailsView, meta: { requiresAuth: true, role: 'Student' } },
    { path: '/student/history', name: 'StudentHistory', component: StudentApplicationHistoryView, meta: { requiresAuth: true, role: 'Student' } }
  ]
})

// Global Navigation Guard for RBAC
// router.beforeEach((to, from, next) => {
//   const token = localStorage.getItem('access_token');
//   const userRole = localStorage.getItem('user_role');

//   console.log('entering to from')

//   if (to.meta.requiresAuth) {
//     console.log('entered auth required route')
//     if (!token) {
//       next({ name: 'Login' });
//     } else if (to.meta.role && to.meta.role !== userRole) {
//       next({ name: 'Login' });
//     } else {
//       next();
//     }
//   } else {
//     if (token && (to.name === 'Login' || to.name === 'Signup')) {
//       next({ name: 'Home' });
//     } else {
//       next();
//     }
//   }
// })

export default router