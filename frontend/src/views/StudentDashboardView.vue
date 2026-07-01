<template>
    <div class="container mt-4">
      <div class="d-flex justify-content-between align-items-center mb-4">
        <div>
          <h2 class="fw-bold text-dark">Student Dashboard</h2>
          <p v-if="studentData" class="text-muted">Welcome back, <strong>{{ studentData.student_name }}</strong></p>
        </div>
      </div>
  
      <div v-if="studentData && !studentData.is_active" class="alert alert-danger shadow-sm border-0 d-flex align-items-center mb-5 p-4" role="alert">
        <div>
          <h4 class="alert-heading fw-bold mb-1">YOU ARE BLACKLISTED</h4>
          <p class="mb-0 text-dark opacity-75">
            Your account has been restricted by the Placement Cell. You can still view active drives and your history, 
            you are not allowed to apply for any new opportunities until further notice.
          </p>
        </div>
      </div>
  
      <div v-if="!isLoading" class="row g-4 mb-5">
        <div class="col-md-4">
          <div class="card border-0 shadow-sm bg-primary text-white p-3 h-100">
            <h6 class="text-uppercase small opacity-75">Total Applications</h6>
            <h1 class="display-5 fw-bold mb-0">{{ stats.applied || 0 }}</h1>
          </div>
        </div>
        <div class="col-md-4">
          <div class="card border-0 shadow-sm bg-success text-white p-3 h-100">
            <h6 class="text-uppercase small opacity-75">Selected Offers</h6>
            <h1 class="display-5 fw-bold mb-0">{{ stats.selected || 0 }}</h1>
          </div>
        </div>
      </div>
  
      <div v-if="!isLoading" class="card shadow-sm border-0">
        <div class="card-header bg-white py-3">
          <h5 class="mb-0 fw-bold">Active Placement Drives</h5>
        </div>
        <div class="table-responsive">
          <table class="table table-hover align-middle mb-0">
            <thead class="table-light text-muted small text-uppercase">
              <tr>
                <th class="ps-4">Job Title / Company</th>
                <th>Package</th>
                <th>Location</th>
                <th class="text-end pe-4">Actions</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="drive in availableDrives" :key="drive.id">
                <td class="ps-4">
                  <div class="fw-bold text-primary">{{ drive.job_title }}</div>
                  <small class="text-muted">{{ drive.drive_name }}</small>
                </td>
                <td>₹{{ drive.salary }} LPA</td>
                <td>{{ drive.location }}</td>
                <td class="text-end pe-4">
                  <router-link :to="'/student/drive/' + drive.id" class="btn btn-sm btn-primary rounded-pill px-4 shadow-sm">
                    View Details
                  </router-link>
                </td>
              </tr>
              <tr v-if="availableDrives.length === 0">
                <td colspan="4" class="text-center py-5 text-muted">
                  No active placement drives found at this time.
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
    name: 'StudentDashboardView',
    data() {
      return {
        studentData: null,
        stats: {},
        availableDrives: [],
        isLoading: true
      };
    },
    methods: {
      async fetchStudentData() {
        this.isLoading = true;
        try {
          const access_token = localStorage.getItem('access_token');
          
          const response = await axios.get('http://127.0.0.1:5000/api/student/dashboard', {
            headers: { Authorization: 'Bearer ' + access_token }
          });
          
          this.studentData = response.data.student;
          this.stats = response.data.stats;
          this.availableDrives = response.data.available_drives;
        } catch (error) {
          console.error("Error fetching student dashboard:", error);
        } finally {
          this.isLoading = false;
        }
      }
    },
    mounted() {
      this.fetchStudentData();
    }
  };
  </script>