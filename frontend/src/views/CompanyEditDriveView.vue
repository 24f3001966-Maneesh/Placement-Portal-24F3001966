<template>
    <div class="container mt-4 mb-5">
      <div class="row justify-content-center">
        <div class="col-md-8">
          
          <div class="d-flex justify-content-between align-items-center mb-4">
            <h2 class="fw-bold text-dark">Edit Placement Drive</h2>
            <router-link to="/company/dashboard" class="btn btn-outline-secondary btn-sm">&laquo; Back</router-link>
          </div>
  
          <div class="card shadow-sm border-0">
            <div class="card-body p-4">
              
              <div v-if="isLoading" class="text-center py-4">
                <div class="spinner-border text-primary"></div>
              </div>
  
              <form v-else @submit.prevent="updateDrive">
                <div v-if="errorMsg" class="alert alert-danger">{{ errorMsg }}</div>
  
                <div class="mb-3">
                  <label class="form-label fw-bold">Drive Title</label>
                  <input type="text" v-model="formData.drive_name" class="form-control" required>
                </div>
  
                <div class="row mb-3">
                  <div class="col-md-6">
                    <label class="form-label fw-bold">Job Role / Title</label>
                    <input type="text" v-model="formData.job_title" class="form-control" required>
                  </div>
                  <div class="col-md-6">
                    <label class="form-label fw-bold">Salary Package (LPA)</label>
                    <input type="number" step="0.1" v-model="formData.salary" class="form-control" required>
                  </div>
                </div>
  
                <div class="row mb-3">
                  <div class="col-md-4">
                    <label class="form-label fw-bold">Location</label>
                    <input type="text" v-model="formData.location" class="form-control" required>
                  </div>
                  <div class="col-md-4">
                    <label class="form-label fw-bold">Min CGPA Required</label>
                    <input type="number" step="0.1" min="0" max="10" v-model="formData.min_cgpa" class="form-control" required>
                  </div>
                  <div class="col-md-4">
                    <label class="form-label fw-bold">Deadline</label>
                    <input type="date" v-model="formData.application_deadline" class="form-control" required>
                  </div>
                </div>
  
                <div class="mb-4">
                  <label class="form-label fw-bold">Job Description</label>
                  <textarea v-model="formData.description" class="form-control" rows="4" required></textarea>
                </div>
  
                <div class="d-grid mt-2 border-top pt-4">
                  <button type="submit" class="btn btn-primary shadow-sm" :disabled="isSaving">
                    {{ isSaving ? 'Saving Changes...' : 'Save Changes' }}
                  </button>
                </div>
  
              </form>
            </div>
          </div>
        </div>
      </div>
    </div>
  </template>
  
  <script>
  import axios from 'axios';
  
  export default {
    name: 'CompanyEditDriveView',
    data() {
      return {
        formData: {},
        isLoading: true,
        isSaving: false,
        errorMsg: ''
      };
    },
    methods: {
      async fetchDriveData() {
        try {
          const token = localStorage.getItem('access_token');
          const driveId = this.$route.params.id;
          const res = await axios.get(`http://127.0.0.1:5000/api/company/drives/${driveId}`, {
            headers: { Authorization: `Bearer ${token}` }
          });
          this.formData = res.data;
          
          if (this.formData.application_deadline) {
            this.formData.application_deadline = new Date(this.formData.application_deadline).toISOString().split('T')[0];
          }
        } catch (err) {
          this.errorMsg = "Failed to load drive details.";
        } finally {
          this.isLoading = false;
        }
      },
      async updateDrive() {
        this.isSaving = true;
        this.errorMsg = '';
        try {
          const token = localStorage.getItem('access_token');
          const driveId = this.$route.params.id;
          await axios.put(`http://127.0.0.1:5000/api/company/drives/${driveId}`, this.formData, {
            headers: { Authorization: `Bearer ${token}` }
          });
          this.$router.push('/company/dashboard');
        } catch (err) {
          this.errorMsg = "Failed to update drive. Please try again.";
        } finally {
          this.isSaving = false;
        }
      }
    },
    mounted() {
      this.fetchDriveData();
    }
  };
  </script>
  
  
  
  