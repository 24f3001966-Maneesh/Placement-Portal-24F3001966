<template>
    <div class="container mt-5">
      <div class="row justify-content-center">
        <div class="col-md-8">
          <router-link to="/student/dashboard" class="btn btn-outline-dark mb-4">&laquo; Back to Dashboard</router-link>
          
          <div v-if="drive" class="card shadow border-0">
            <div class="card-header bg-dark text-white p-4">
              <h2 class="fw-bold mb-1">{{ drive.job_title }}</h2>
              <h5 class="text-light opacity-75">{{ drive.drive_name }}</h5>
            </div>
            <div class="card-body p-4">
              <div class="row mb-4 text-center border-bottom pb-4">
                <div class="col-4 border-end">
                  <div class="small text-muted text-uppercase mt-1">Salary</div>
                  <div class="fw-bold">₹{{ drive.salary }} LPA</div>
                </div>
                <div class="col-4 border-end">
                  <div class="small text-muted text-uppercase mt-1">Location</div>
                  <div class="fw-bold">{{ drive.location }}</div>
                </div>
                <div class="col-4">
                  <div class="small text-muted text-uppercase mt-1">Min CGPA</div>
                  <div class="fw-bold">{{ drive.min_cgpa }}</div>
                </div>
              </div>
              
              <h6 class="fw-bold text-dark text-uppercase mb-3">Job Description</h6>
              <p class="text-muted mb-4">{{ drive.description }}</p>
  
              <div class="mt-4 pt-3 border-top text-center">
                <div v-if="successMsg" class="alert alert-success">{{ successMsg }}</div>
                <div v-if="errorMsg" class="alert alert-danger">{{ errorMsg }}</div>
                
                <button @click="applyForDrive" class="btn btn-primary btn-lg px-5 shadow-sm fw-bold">
                  Apply for this Position
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </template>
  
  <script>
  import axios from 'axios';
  export default {
    name: 'StudentDriveDetailsView',
    data() { return { drive: null, successMsg: '', errorMsg: '' }; },
    methods: {
      async fetchDrive() {
        // Fetching from dashboard data or a specific endpoint
        const token = localStorage.getItem('access_token');
        const res = await axios.get('http://127.0.0.1:5000/api/student/dashboard', { headers: { Authorization: `Bearer ${token}` } });
        this.drive = res.data.available_drives.find(d => d.id == this.$route.params.id);
      },
      async applyForDrive() {
        try {
          const token = localStorage.getItem('access_token');
          await axios.post('http://127.0.0.1:5000/api/student/apply', 
            { drive_id: this.drive.id }, 
            { headers: { Authorization: `Bearer ${token}` } }
          );
          this.successMsg = "Application submitted successfully!";
        } catch (e) {
          this.errorMsg = e.response?.data?.message || "Failed to apply.";
        }
      }
    },
    mounted() { this.fetchDrive(); }
  };
  </script>
