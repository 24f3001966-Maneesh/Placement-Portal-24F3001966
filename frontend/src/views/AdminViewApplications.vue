<template>
    <div class="container mt-4 mb-5">
      
      <div v-if="isLoading" class="text-center py-5">
        <div class="spinner-border text-primary" role="status"></div>
        <p class="mt-2 text-muted">Loading applicants data...</p>
      </div>
  
      <div v-else>
        <div class="d-flex justify-content-between align-items-center mb-4 border-bottom pb-3">
          <div>
            <h2 class="fw-bold mb-0">{{ drive.job_title }}</h2>
            <p class="text-muted mb-0">{{ drive.company_name }} | {{ drive.drive_name }}</p>
          </div>
          <router-link to="/admin/drives" class="btn btn-outline-dark shadow-sm">
            &laquo; Back to Drives
          </router-link>
        </div>
  
        <div class="card shadow-sm border-0">
          <div class="card-header bg-white py-3">
            <h5 class="mb-0 fw-bold text-primary">Total Applicants: {{ applications.length }}</h5>
          </div>
          <div class="card-body p-0">
            <div class="table-responsive">
              <table class="table table-hover align-middle mb-0">
                <thead class="table-light text-muted small text-uppercase">
                  <tr>
                    <th class="ps-4">Student Name</th>
                    <th>Roll Number</th>
                    <th>Department</th>
                    <th>CGPA</th>
                    <th class="text-center">Application Status</th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-for="app in applications" :key="app.id">
                    <td class="ps-4">
                      <div class="fw-bold text-dark">{{ app.student_name }}</div>
                      <small class="text-muted">{{ app.student_email }}</small>
                    </td>
                    <td>{{ app.student_id_number }}</td>
                    <td>{{ app.department }}</td>
                    <td><span class="badge bg-light text-dark border">{{ app.cgpa }}</span></td>
                    <td class="text-center">
                      <span class="badge rounded-pill px-3" 
                            :class="{
                              'bg-success': app.status.toLowerCase() === 'selected',
                              'bg-danger': app.status.toLowerCase() === 'rejected',
                              'bg-info text-white': app.status.toLowerCase() !== 'selected' && app.status.toLowerCase() !== 'rejected'
                            }">
                        {{ app.status }}
                      </span>
                    </td>
                  </tr>
                  <tr v-if="applications.length === 0">
                    <td colspan="5" class="text-center py-5 text-muted">No students have applied for this drive yet.</td>
                  </tr>
                </tbody>
              </table>
            </div>
          </div>
        </div>
      </div>
    </div>
  </template>
  
  <script>
  import axios from 'axios';
  
  export default {
    name: 'AdminViewApplications',
    data() {
      return {
        drive: {},
        applications: [],
        isLoading: true
      };
    },
    methods: {
      async fetchApplications() {
        this.isLoading = true;
        try {
          const token = localStorage.getItem('access_token');
          const driveId = this.$route.params.id; // Get the ID from the URL
          
          const response = await axios.get(`http://127.0.0.1:5000/api/admin/drives/${driveId}/applications`, {
            headers: { Authorization: `Bearer ${token}` }
          });
          
          this.drive = response.data.drive;
          this.applications = response.data.applications;
        } catch (error) {
          console.error("Failed to load applications:", error);
        } finally {
          this.isLoading = false;
        }
      }
    },
    mounted() {
      this.fetchApplications();
    }
  };
  </script>