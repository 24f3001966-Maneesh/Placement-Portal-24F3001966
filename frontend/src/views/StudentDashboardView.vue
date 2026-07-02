<template>
  <div class="container mt-4 mb-5">
    <div class="d-flex justify-content-between align-items-center mb-4">
      <div>
        <h2 class="fw-bold text-dark">Student Dashboard</h2>
        <p v-if="studentData" class="text-muted mb-0">Welcome back, <strong>{{ studentData?.student_name }}</strong></p>
      </div>
      <div class="d-flex gap-2">
        <router-link to="/student/history" class="btn btn-outline-secondary shadow-sm">Applications History</router-link>
        <router-link to="/student/profile" class="btn btn-outline-primary shadow-sm">Edit Profile</router-link>
      </div>
    </div>

    <div v-if="isLoading" class="text-center py-5">
      <div class="spinner-border text-primary" role="status"></div>
    </div>

    <div v-else-if="studentData">
      
      <div v-if="!studentData.is_active" class="alert alert-danger shadow-sm mb-4">
        <h5 class="alert-heading fw-bold">Account Restricted</h5>
        <p class="mb-0">Your account has been blacklisted by the placement cell. You cannot apply for new placement drives. Please contact the administrator.</p>
      </div>

      <div class="row g-4 mb-5">
        <div class="col-md-6">
          <div class="card border-0 shadow-sm bg-primary text-white p-3 h-100">
            <h6 class="text-uppercase small opacity-75">Total Applications Sent</h6>
            <h1 class="display-5 fw-bold mb-0">{{ stats.applied || 0 }}</h1>
          </div>
        </div>
        <div class="col-md-6">
          <div class="card border-0 shadow-sm bg-success text-white p-3 h-100">
            <h6 class="text-uppercase small opacity-75">Offers / Selections</h6>
            <h1 class="display-5 fw-bold mb-0">{{ stats.selected || 0 }}</h1>
          </div>
        </div>
      </div>

      <div class="card shadow-sm border-0">
        <div class="card-header bg-white py-3">
          <h5 class="mb-0 fw-bold text-success">Active Placement Drives</h5>
        </div>
        <div class="table-responsive p-0">
          <table class="table table-hover align-middle mb-0">
            <thead class="table-light">
              <tr>
                <th class="ps-3">Company & Role</th>
                <th>Package (LPA)</th>
                <th>Location</th>
                <th>Min CGPA</th>
                <th class="text-end pe-4">Actions</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="drive in availableDrives" :key="drive.id">
                <td class="ps-3">
                  <div class="fw-bold text-dark">{{ drive.company_name }}</div>
                  <small class="text-muted">{{ drive.job_title }}</small>
                </td>
                <td class="fw-bold text-success">₹{{ drive.salary }}</td>
                <td>{{ drive.location }}</td>
                <td>
                  <span :class="parseFloat(studentData.cgpa) >= parseFloat(drive.eligibility_criteria) ? 'text-success' : 'text-danger fw-bold'">
                    {{ drive.eligibility_criteria }}
                  </span>
                </td>
                <td class="text-end pe-4">
                  <router-link :to="'/student/drive/' + drive.id" class="btn btn-sm btn-primary px-3 shadow-sm">
                    View Details
                  </router-link>
                </td>
              </tr>
              <tr v-if="availableDrives && availableDrives.length === 0">
                <td colspan="5" class="text-center py-5 text-muted">No active placement drives found at this time.</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
    
    <div v-else class="alert alert-danger mt-4">
      Failed to load dashboard data. Please try refreshing the page.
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
    async fetchDashboard() {
      try {
        const token = localStorage.getItem('access_token');
        const res = await axios.get('http://127.0.0.1:5000/api/student/dashboard', {
          headers: { Authorization: `Bearer ${token}` }
        });
        
        this.studentData = res.data.student;
        this.stats = res.data.stats || {};
        this.availableDrives = res.data.available_drives || [];
      } catch (err) {
        console.error("Failed to load dashboard:", err);
      } finally {
        this.isLoading = false;
      }
    }
  },
  mounted() {
    this.fetchDashboard();
  }
};
</script>