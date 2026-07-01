<template>
    <div class="container mt-5 mb-5">
      <div class="row justify-content-center">
        <div class="col-md-6">
          <div class="card shadow-sm border-0 p-4">
            <h3 class="text-center mb-4 fw-bold">Edit Company Profile</h3>
            
            <div v-if="successMsg" class="alert alert-success">{{ successMsg }}</div>
            <div v-if="errorMsg" class="alert alert-danger">{{ errorMsg }}</div>
  
            <div v-if="isLoading" class="text-center py-4">
              <div class="spinner-border text-primary"></div>
            </div>
  
            <form v-else @submit.prevent="updateProfile">
              <div class="mb-3">
                <label class="form-label fw-bold">Company Name</label>
                <input type="text" v-model="formData.company_name" class="form-control" required disabled>
                <small class="text-muted">Company name cannot be changed after registration.</small>
              </div>
  
              <div class="mb-3">
                <label class="form-label fw-bold">Industry</label>
                <select v-model="formData.industry" class="form-select" required>
                  <option value="IT Services">IT / Software</option>
                  <option value="Finance">Finance</option>
                  <option value="Manufacturing">Manufacturing</option>
                  <option value="Healthcare">Healthcare</option>
                  <option value="E-commerce">E-commerce</option>
                </select>
              </div>
  
              <div class="mb-3">
                <label class="form-label fw-bold">HR Contact Phone</label>
                <input type="tel" v-model="formData.hr_contact" class="form-control" pattern="[0-9]{10}" placeholder="10-digit number" required>
              </div>
  
              <div class="mb-3">
                <label class="form-label fw-bold">HR Email Address</label>
                <input type="email" v-model="formData.hr_email" class="form-control" required>
              </div>
  
              <div class="mb-4">
                <label class="form-label fw-bold">Website</label>
                <input type="url" v-model="formData.website" class="form-control" placeholder="https://www.example.com">
              </div>
  
              <div class="d-grid gap-2">
                <button type="submit" class="btn btn-primary shadow-sm" :disabled="isSaving">
                  {{ isSaving ? 'Saving...' : 'Save Changes' }}
                </button>
                <router-link to="/company/dashboard" class="btn btn-outline-secondary">Cancel</router-link>
              </div>
            </form>
          </div>
        </div>
      </div>
    </div>
  </template>
  
  <script>
  import axios from 'axios';
  
  export default {
    name: 'CompanyProfileView',
    data() {
      return {
        formData: {},
        isLoading: true,
        isSaving: false,
        successMsg: '',
        errorMsg: ''
      };
    },
    methods: {
      async fetchProfile() {
        try {
          const token = localStorage.getItem('access_token');
          const res = await axios.get('http://127.0.0.1:5000/api/company/dashboard', {
            headers: { Authorization: `Bearer ${token}` }
          });
          this.formData = res.data.company; 
        } catch (err) {
          this.errorMsg = "Failed to load profile data.";
        } finally {
          this.isLoading = false;
        }
      },
      async updateProfile() {
        this.isSaving = true;
        this.successMsg = '';
        this.errorMsg = '';
        try {
          const token = localStorage.getItem('access_token');
          await axios.put('http://127.0.0.1:5000/api/company/profile', this.formData, {
            headers: { Authorization: `Bearer ${token}` }
          });
          this.successMsg = "Profile updated successfully!";
        } catch (err) {
          this.errorMsg = "Failed to update profile. " + (err.response?.data?.message || "");
        } finally {
          this.isSaving = false;
        }
      }
    },
    mounted() {
      this.fetchProfile();
    }
  };
  </script>
  