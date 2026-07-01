<template>
  <div class="container mt-4 mb-5">
    <div class="d-flex justify-content-between align-items-center mb-4">
      <h2 class="text-dark fw-bold">Admin Dashboard</h2>
    </div>

    <div v-if="isLoading" class="text-center mt-5 py-5">
      <div class="spinner-border text-primary" role="status"></div>
      <p class="mt-2 text-muted">Loading dashboard...</p>
    </div>

    <div v-else class="row">
      
      <div class="col-md-4">
        <h5 class="mb-3 text-uppercase fw-bold text-muted small">Platform Overview</h5>
        
        <div class="card shadow-sm mb-3 border-start border-dark border-4">
          <div class="card-body">
            <h6 class="card-subtitle mb-2 text-muted">Total Companies</h6>
            <h2 class="card-title mb-1 fw-bold text-dark">{{ stats.total_companies || 0 }}</h2>
            <small v-if="stats.pending_companies > 0" class="text-danger fw-bold">{{ stats.pending_companies }} Pending Approval</small>
            <small v-else class="text-success fw-bold">All Approved</small>
          </div>
        </div>

        <div class="card shadow-sm mb-3 border-start border-primary border-4">
          <div class="card-body">
            <h6 class="card-subtitle mb-2 text-muted">Total Students</h6>
            <h2 class="card-title mb-1 fw-bold text-dark">{{ stats.total_students || 0 }}</h2>
            <small class="text-primary fw-bold">{{ stats.active_students || 0 }} Active</small>
          </div>
        </div>

        <div class="card shadow-sm mb-3 border-start border-info border-4">
          <div class="card-body">
            <h6 class="card-subtitle mb-2 text-muted">Total Drives</h6>
            <h2 class="card-title mb-1 fw-bold text-dark">{{ stats.total_drives || 0 }}</h2>
            <small v-if="stats.pending_drives > 0" class="text-warning text-dark fw-bold">{{ stats.pending_drives }} Pending Approval</small>
            <small v-else class="text-info text-dark fw-bold">Active & Closed</small>
          </div>
        </div>

        <div class="card shadow-sm mb-3 border-start border-success border-4">
          <div class="card-body">
            <h6 class="card-subtitle mb-2 text-muted">Total Placements</h6>
            <h2 class="card-title mb-1 fw-bold text-dark">{{ stats.total_placements || 0 }}</h2>
            <small class="text-success fw-bold">From {{ stats.total_applications || 0 }} Applications</small>
          </div>
        </div>
      </div>

      <div class="col-md-8">
        <h5 class="mb-3 text-uppercase fw-bold text-muted small">Action Center</h5>
        
        <div class="row g-3">
          <div class="col-sm-6">
            <div class="card h-100 text-center shadow-sm border-0 py-4 bg-light">
              <div class="card-body">
                <h5 class="card-title fw-bold text-dark">Company Approvals</h5>
                <p class="card-text text-muted small">Review new company registrations.</p>
                <div class="mb-3">
                  <span v-if="stats.pending_companies > 0" class="badge rounded-pill bg-danger">
                    {{ stats.pending_companies }} New Registrations
                  </span>
                  <span v-else class="text-success small fw-bold">All Caught Up</span>
                </div>
                <router-link to="/admin/companies" class="btn btn-secondary w-75 shadow-sm">Companies</router-link>
              </div>
            </div>
          </div>

          <div class="col-sm-6">
            <div class="card h-100 text-center shadow-sm border-0 py-4 bg-light">
              <div class="card-body">
                <h5 class="card-title fw-bold text-primary">Drive Management</h5>
                <p class="card-text text-muted small">Approve or close placement drives.</p>
                <div class="mb-3">
                  <span v-if="stats.pending_drives > 0" class="badge rounded-pill bg-warning text-dark">
                    {{ stats.pending_drives }} Pending Drives
                  </span>
                  <span v-else class="text-success small fw-bold">All Caught Up</span>
                </div>
                <router-link to="/admin/drives" class="btn btn-primary w-75 shadow-sm">Manage Drives</router-link>
              </div>
            </div>
          </div>

          <div class="col-sm-6">
            <div class="card h-100 text-center shadow-sm border-0 py-4 bg-light">
              <div class="card-body">
                <h5 class="card-title fw-bold text-info">Student Management</h5>
                <p class="card-text text-muted small">Review accounts and handle blacklisting.</p>
                <div class="mb-3">
                  <span class="badge rounded-pill bg-info text-dark">
                    {{ stats.active_students !== undefined ? stats.active_students : 0 }} Active Students
                  </span>
                </div>
                <router-link to="/admin/students" class="btn btn-info text-white w-75 shadow-sm">Manage Students</router-link>
              </div>
            </div>
          </div>

          <div class="col-sm-6">
            <div class="card h-100 text-center shadow-sm border-0 py-4 bg-light">
              <div class="card-body">
                <h5 class="card-title fw-bold text-success">Summary & Analytics</h5>
                <p class="card-text text-muted small">View placement metrics and platform trends.</p>
                <div class="mb-3 mt-4">
                  </div>
                <router-link to="/admin/summary" class="btn btn-success w-75 shadow-sm">View Summary</router-link>
              </div>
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
  name: 'AdminDashboardView',
  data() {
    return {
      stats: {},
      isLoading: true
    };
  },
  methods: {
    async fetchDashboardData() {
      this.isLoading = true;
      try {
        const access_token = localStorage.getItem('access_token');
        const response = await axios.get('http://127.0.0.1:5000/api/admin/dashboard', {
          headers: { Authorization: 'Bearer ' + access_token }
        });
        this.stats = response.data;
      } catch (error) {
        console.error("Failed to fetch admin dashboard:", error);
        if (error.response && error.response.status === 401) {
            this.$router.push('/login');
        }
      } finally {
        this.isLoading = false;
      }
    }
  },
  mounted() {
    this.fetchDashboardData();
  }
};
</script>