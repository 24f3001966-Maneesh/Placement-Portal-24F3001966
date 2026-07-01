<template>
  <div class="container mt-4 mb-5">
    <div class="row justify-content-center">
      <div class="col-md-8">
        <div class="d-flex justify-content-between align-items-center mb-4">
          <h2 class="fw-bold text-dark">Create Placement Drive</h2>
          <router-link to="/company/dashboard" class="btn btn-outline-secondary btn-sm">&laquo; Back</router-link>
        </div>

        <div class="card shadow-sm border-0">
          <div class="card-body p-4">
            <div v-if="errorMessage" class="alert alert-danger">{{ errorMessage }}</div>

            <form @submit.prevent="submitDrive">
              <div class="mb-3">
                <label class="form-label fw-bold">Drive Title</label>
                <input type="text" v-model="formData.drive_name" class="form-control" placeholder="e.g., Summer 2026 Software Engineering" required>
              </div>

              <div class="row mb-3">
                <div class="col-md-6">
                  <label class="form-label fw-bold">Job Role / Title</label>
                  <input type="text" v-model="formData.job_title" class="form-control" placeholder="e.g., Frontend Developer" required>
                </div>
                <div class="col-md-6">
                  <label class="form-label fw-bold">Salary Package (LPA)</label>
                  <input type="number" step="0.1" v-model="formData.salary" class="form-control" placeholder="e.g., 12.5" required>
                </div>
              </div>

              <div class="row mb-3">
                <div class="col-md-4">
                  <label class="form-label fw-bold">Location</label>
                  <input type="text" v-model="formData.location" class="form-control" placeholder="e.g., Bangalore" required>
                </div>
                <div class="col-md-4">
                  <label class="form-label fw-bold">Min CGPA</label>
                  <input type="number" step="0.1" min="0" max="10" v-model="formData.min_cgpa" class="form-control" placeholder="e.g., 7.5" required>
                </div>
                <!-- NEW: Application Deadline Field -->
                <div class="col-md-4">
                  <label class="form-label fw-bold">Deadline</label>
                  <input type="date" v-model="formData.application_deadline" class="form-control" required>
                </div>
              </div>

              <div class="mb-4">
                <label class="form-label fw-bold">Job Description</label>
                <textarea v-model="formData.description" class="form-control" rows="4" placeholder="Detail the responsibilities, requirements, and benefits..." required></textarea>
              </div>

              <div class="d-grid mt-2 border-top pt-4">
                <button type="submit" class="btn btn-success" :disabled="isLoading">
                  {{ isLoading ? 'Publishing Drive...' : 'Publish Placement Drive' }}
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
  name: 'CreateDriveView',
  data() {
    return {
      formData: {
        drive_name: '',
        job_title: '',
        salary: '',
        location: '',
        min_cgpa: '',
        description: '',
        application_deadline: '' // <-- Added deadline here
      },
      isLoading: false,
      errorMessage: ''
    };
  },
  methods: {
    async submitDrive() {
      this.isLoading = true;
      this.errorMessage = '';
      try {
        const token = localStorage.getItem('access_token');
        await axios.post('http://127.0.0.1:5000/api/company/drives', this.formData, {
          headers: { Authorization: `Bearer ${token}` }
        });
        this.$router.push('/company/dashboard');
      } catch (error) {
        if (error.response && error.response.data) {
          this.errorMessage = error.response.data.message || "Failed to create drive.";
        } else {
          this.errorMessage = "An unexpected server error occurred.";
        }
      } finally {
        this.isLoading = false;
      }
    }
  }
};
</script>

