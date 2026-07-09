<template>
  <div class="container mt-4 mb-5">
    <div class="d-flex justify-content-between align-items-center mb-4">
      <h2 class="fw-bold text-dark">Application History</h2>
      
      <div class="d-flex gap-2">
        <button @click="triggerCSVExport" class="btn btn-warning shadow-sm fw-bold" :disabled="isExporting">
          <i class="bi bi-download me-1"></i> {{ isExporting ? 'Exporting...' : 'Export History (CSV)' }}
        </button>
        <router-link to="/student/dashboard" class="btn btn-outline-dark shadow-sm">&laquo; Back to Dashboard</router-link>
      </div>
    </div>

    <div v-if="exportMessage" class="alert alert-success shadow-sm border-0 mb-4">
      {{ exportMessage }}
    </div>

    <div v-if="isLoading" class="text-center py-5">
      <div class="spinner-border text-primary"></div>
    </div>

    <div v-else class="card shadow-sm border-0">
      <div class="table-responsive">
        <table class="table table-hover align-middle mb-0">
          <thead class="table-dark">
            <tr>
              <th class="ps-4">Company</th>
              <th>Job Title</th>
              <th>Applied On</th>
              <th class="text-center">Current Status</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="app in applications" :key="app.id">
              <td class="ps-4 fw-bold text-dark">{{ app.company_name }}</td>
              <td>{{ app.job_title }}</td>
              <td>{{ formatDate(app.application_date) }}</td>
              <td class="text-center">
                <span class="badge rounded-pill px-3 py-2" 
                      :class="{
                        'bg-success': app.status.toLowerCase() === 'selected', 
                        'bg-primary': app.status.toLowerCase() === 'shortlisted', 
                        'bg-danger': app.status.toLowerCase() === 'rejected', 
                        'bg-secondary': app.status.toLowerCase() === 'applied' || app.status.toLowerCase() === 'pending'
                      }">
                  {{ app.status.toUpperCase() }}
                </span>
              </td>
            </tr>
            <tr v-if="applications.length === 0">
              <td colspan="4" class="text-center py-5 text-muted">You haven't applied to any drives yet.</td>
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
  name: 'StudentApplicationHistoryView',
  data() { 
    return {
       applications: [],
       isLoading: true,
       isExporting: false,       // State for button loading text
       exportMessage: ''         // State for the success alert
    }; 
  },
  methods: {
    formatDate(dateString) {
      if (!dateString) return 'N/A';
      return new Date(dateString).toLocaleDateString();
    },
    async fetchHistory() {
      try {
        const token = localStorage.getItem('access_token');
        const res = await axios.get('http://127.0.0.1:5000/api/student/applications', { 
          headers: { Authorization: `Bearer ${token}` } 
        });
        this.applications = res.data;
      } catch (err) {
        console.error("Failed to load history.");
      } finally {
        this.isLoading = false;
      }
    },
    async triggerCSVExport() {
      this.isExporting = true;
      this.exportMessage = '';
      try {
        const token = localStorage.getItem('access_token');
        // Trigger the backend task
        const res = await axios.post('http://127.0.0.1:5000/api/student/export', {}, {
          headers: { Authorization: `Bearer ${token}` }
        });
        
        // Display the backend response ("Export job started!...")
        this.exportMessage = res.data.message; 
        
        // Auto-hide the message after 5 seconds
        setTimeout(() => { this.exportMessage = ''; }, 5000);
      } catch (err) {
        alert("Failed to trigger export job.");
      } finally {
        this.isExporting = false;
      }
    }
  },
  mounted() { 
    this.fetchHistory();
  }
};
</script>