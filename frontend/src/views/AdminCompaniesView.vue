<template>
    <div class="container mt-4 mb-5">
      <div class="d-flex justify-content-between align-items-center mb-4">
        <h2 class="fw-bold text-dark">Manage Companies</h2>
        <router-link to="/admin/dashboard" class="btn btn-outline-secondary btn-sm">&laquo; Back to Dashboard</router-link>
      </div>
  
      <div v-if="errorMessage" class="alert alert-danger alert-dismissible fade show">
        {{ errorMessage }}
        <button type="button" class="btn-close" @click="errorMessage = ''"></button>
      </div>
  
      <div v-if="successMessage" class="alert alert-success alert-dismissible fade show">
        {{ successMessage }}
        <button type="button" class="btn-close" @click="successMessage = ''"></button>
      </div>
  
      <div class="card shadow-sm border-0">
        <div class="card-header bg-white py-3">
          <h5 class="mb-0 fw-bold">Company Directory</h5>
        </div>
        
        <div v-if="isLoading" class="text-center py-5">
          <div class="spinner-border text-primary" role="status"></div>
          <p class="mt-2 text-muted">Loading companies...</p>
        </div>
  
        <div v-else class="table-responsive">
          <table class="table table-hover align-middle mb-0">
            <thead class="table-light text-muted small text-uppercase">
              <tr>
                <th class="ps-4">Company Name</th>
                <th>Industry</th>
                <th>HR Contact</th>
                <th>Status</th>
                <th class="text-end pe-4">Actions</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="company in companies" :key="company.id">
                <td class="ps-4 fw-bold text-dark">{{ company.company_name }}</td>
                <td>{{ company.industry }}</td>
                <td>
                  <div>{{ company.hr_email }}</div>
                  <small class="text-muted">{{ company.hr_contact }}</small>
                </td>
                <td>
                  <span class="badge" 
                        :class="company.is_active ? 'bg-success' : 'bg-warning text-dark'">
                    {{ company.is_active ? 'Approved' : 'Pending' }}
                  </span>
                </td>
                <td class="text-end pe-4">
                  <button v-if="!company.is_active" @click="approveCompany(company.id)" class="btn btn-sm btn-success shadow-sm me-2">
                    Approve
                  </button>
                  <button @click="deleteCompany(company.id)" class="btn btn-sm btn-danger shadow-sm">
                    Delete
                  </button>
                </td>
              </tr>
              <tr v-if="companies.length === 0">
                <td colspan="5" class="text-center py-5 text-muted">
                  No companies registered yet.
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </template>
  
  <script>
  import axios from 'axios';
  
  export default {
    name: 'AdminCompaniesView',
    data() {
      return {
        companies: [],
        isLoading: true,
        errorMessage: '',
        successMessage: ''
      };
    },
    methods: {
      async fetchCompanies() {
        this.isLoading = true;
        try {
          const token = localStorage.getItem('access_token');
          const response = await axios.get('http://127.0.0.1:5000/api/admin/companies', {
            headers: { Authorization: `Bearer ${token}` }
          });
          this.companies = response.data.companies || [];
        } catch (error) {
          this.errorMessage = "Failed to load companies.";
          console.error(error);
        } finally {
          this.isLoading = false;
        }
      },
      async approveCompany(companyId) {
        try {
          const token = localStorage.getItem('access_token');
          await axios.post(`http://127.0.0.1:5000/api/admin/companies/${companyId}/approve`, {}, {
            headers: { Authorization: `Bearer ${token}` }
          });
          this.successMessage = "Company approved successfully.";
          this.fetchCompanies(); // Refresh the list
        } catch (error) {
          this.errorMessage = "Failed to approve company.";
        }
      },
      async deleteCompany(companyId) {
        if (!confirm("Are you sure you want to delete this company? This action cannot be undone.")) return;
        
        try {
          const token = localStorage.getItem('access_token');
          await axios.delete(`http://127.0.0.1:5000/api/admin/companies/${companyId}`, {
            headers: { Authorization: `Bearer ${token}` }
          });
          this.successMessage = "Company deleted successfully.";
          this.fetchCompanies(); // Refresh the list
        } catch (error) {
          this.errorMessage = "Failed to delete company.";
        }
      }
    },
    mounted() {
      this.fetchCompanies();
    }
  };
  </script>