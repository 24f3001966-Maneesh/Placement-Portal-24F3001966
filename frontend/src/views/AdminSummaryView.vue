<template>
  <div class="container mt-4 mb-5">
    <div class="d-flex justify-content-between align-items-center mb-4">
      <h2 class="fw-bold text-dark">System Summary</h2>
      <router-link to="/admin/dashboard" class="btn btn-outline-dark shadow-sm">
        &laquo; Back to Dashboard
      </router-link>
    </div>

    <div v-if="isLoading" class="text-center mt-5 py-5">
      <div class="spinner-border text-primary" role="status"></div>
      <p class="mt-2 text-muted">Calculating analytics...</p>
    </div>

    <div v-else>
      <div class="row g-4 mb-4">
        <div class="col-md-4">
          <div class="card border-0 shadow-sm bg-success text-white p-4 h-100">
            <h6 class="text-uppercase small opacity-75">Students Placed</h6>
            <h1 class="display-5 fw-bold mb-0">{{ stats.total_placements !== undefined ? stats.total_placements : 0 }}</h1>
            <p class="mb-0 small">Total confirmed offers</p>
          </div>
        </div>
        <div class="col-md-4">
          <div class="card border-0 shadow-sm bg-primary text-white p-4 h-100">
            <h6 class="text-uppercase small opacity-75">Total Applications</h6>
            <h1 class="display-5 fw-bold mb-0">{{ stats.total_applications !== undefined ? stats.total_applications : 0 }}</h1>
            <p class="mb-0 small">Processed through the portal</p>
          </div>
        </div>
        <div class="col-md-4">
          <div class="card border-0 shadow-sm bg-dark text-white p-4 h-100">
            <h6 class="text-uppercase small opacity-75">Total Drives</h6>
            <h1 class="display-5 fw-bold mb-0">{{ stats.total_drives !== undefined ? stats.total_drives : 0 }}</h1>
            <p class="mb-0 small">Hosted by registered companies</p>
          </div>
        </div>
      </div>

      <h5 class="mb-3 fw-bold text-secondary mt-5">Detailed Breakdown</h5>
      
      <div class="row g-4">
        
        <div class="col-md-6">
          <div class="card border-0 shadow-sm h-100">
            <div class="card-header bg-white py-3">
              <h5 class="mb-0 fw-bold text-secondary">Company Registrations</h5>
            </div>
            <div class="card-body">
              <div class="d-flex justify-content-between mb-3 border-bottom pb-2">
                <span>Total Registered</span>
                <span class="text-primary fw-bold">{{ stats.total_companies !== undefined ? stats.total_companies : 0 }}</span>
              </div>
              <div class="d-flex justify-content-between mb-3 border-bottom pb-2">
                <span>Approved Companies</span>
                <span class="text-success fw-bold">{{ (stats.total_companies || 0) - (stats.pending_companies || 0) }}</span>
              </div>
              <div class="d-flex justify-content-between">
                <span>Pending Approvals</span>
                <span class="text-warning fw-bold">{{ stats.pending_companies !== undefined ? stats.pending_companies : 0 }}</span>
              </div>
            </div>
          </div>
        </div>

        <div class="col-md-6">
          <div class="card border-0 shadow-sm h-100">
            <div class="card-header bg-white py-3">
              <h5 class="mb-0 fw-bold text-secondary">Drive Updates</h5>
            </div>
            <div class="card-body">
              <div class="d-flex justify-content-between mb-3 border-bottom pb-2">
                <span>Total Drives Conducted</span>
                <span class="fw-bold">{{ stats.total_drives !== undefined ? stats.total_drives : 0 }}</span>
              </div>
              <div class="d-flex justify-content-between mb-3 border-bottom pb-2">
                <span>Total Student Applications</span>
                <span class="text-primary fw-bold">{{ stats.total_applications !== undefined ? stats.total_applications : 0 }}</span>
              </div>
              <div class="d-flex justify-content-between">
                <span>Successful Selections</span>
                <span class="text-success fw-bold">{{ stats.total_placements !== undefined ? stats.total_placements : 0 }}</span>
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
  name: 'AdminSummaryView',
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
        console.error("Failed to fetch analytics:", error);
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