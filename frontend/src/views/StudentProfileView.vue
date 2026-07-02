<template>
    <div class="container mt-5 mb-5">
      <div class="row justify-content-center">
        <div class="col-md-6">
          <div class="card shadow-sm border-0 p-4">
            <h3 class="text-center mb-4 fw-bold">Edit Student Profile</h3>
            
            <div v-if="successMsg" class="alert alert-success">{{ successMsg }}</div>
            <div v-if="errorMsg" class="alert alert-danger">{{ errorMsg }}</div>
  
            <div v-if="isLoading" class="text-center py-4">
              <div class="spinner-border text-primary"></div>
            </div>
  
            <form v-else @submit.prevent="updateProfile">
              <div class="row mb-3">
                <div class="col-md-6">
                  <label class="form-label fw-bold">Full Name</label>
                  <input type="text" v-model="formData.student_name" class="form-control bg-light" disabled>
                </div>
                <div class="col-md-6">
                  <label class="form-label fw-bold">Roll Number</label>
                  <input type="text" v-model="formData.student_id_number" class="form-control bg-light" disabled>
                </div>
              </div>
  
              <div class="row mb-3">
                <div class="col-md-6">
                  <label class="form-label fw-bold">Email Address</label>
                  <input type="email" v-model="formData.student_email" class="form-control" required>
                </div>
                <div class="col-md-6">
                  <label class="form-label fw-bold">Contact Number</label>
                  <input type="tel" v-model="formData.contact_info" class="form-control" pattern="[0-9]{10}" required>
                </div>
              </div>
  
              <div class="row mb-4">
                <div class="col-md-6">
                  <label class="form-label fw-bold text-primary">Current CGPA</label>
                  <input type="number" step="0.01" min="0" max="10" v-model="formData.cgpa" class="form-control border-primary" required>
                  <small class="text-muted">Impacts drive eligibility.</small>
                </div>
                <div class="col-md-6">
                  <label class="form-label fw-bold">Resume Link (URL)</label>
                  <input type="url" v-model="formData.resume_path" class="form-control" placeholder="Google Drive/Portfolio URL">
                </div>
              </div>
  
              <div class="d-grid gap-2 pt-2 border-top">
                <button type="submit" class="btn btn-primary shadow-sm" :disabled="isSaving">
                  {{ isSaving ? 'Saving...' : 'Save Changes' }}
                </button>
                <router-link to="/student/dashboard" class="btn btn-outline-secondary">Cancel</router-link>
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
    name: 'StudentProfileView',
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
          const res = await axios.get('http://127.0.0.1:5000/api/student/dashboard', {
            headers: { Authorization: `Bearer ${token}` }
          });
          this.formData = res.data.student;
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
          await axios.put('http://127.0.0.1:5000/api/student/profile', this.formData, {
            headers: { Authorization: `Bearer ${token}` }
          });
          this.successMsg = "Profile updated successfully!";
        } catch (err) {
          this.errorMsg = "Failed to update profile.";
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