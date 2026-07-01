<template>
    <div class="container mt-4 mb-5">
      <div class="d-flex justify-content-between align-items-center mb-4">
        <h2 class="fw-bold text-dark">Application History</h2>
        <router-link to="/student/dashboard" class="btn btn-outline-dark shadow-sm">&laquo; Back to Dashboard</router-link>
      </div>
  
      <div class="card shadow-sm border-0">
        <div class="table-responsive">
          <table class="table table-hover align-middle mb-0">
            <thead class="table-dark">
              <tr>
                <th class="ps-4">App ID</th>
                <th>Drive ID</th>
                <th>Applied On</th>
                <th>Status</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="app in applications" :key="app.id">
                <td class="ps-4 text-muted small">{{ app.id }}</td>
                <td class="fw-bold text-primary">Drive #{{ app.drive_id }}</td>
                <td>{{ new Date(app.application_date).toLocaleDateString() }}</td>
                <td>
                  <span class="badge rounded-pill px-3" :class="{'bg-success': app.status === 'selected', 'bg-primary': app.status === 'shortlisted', 'bg-danger': app.status === 'rejected', 'bg-secondary': app.status === 'Applied'}">
                    {{ app.status }}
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
    data() { return { applications: [] }; },
    methods: {
      async fetchHistory() {
        const token = localStorage.getItem('access_token');
        const res = await axios.get('http://127.0.0.1:5000/api/student/applications', { headers: { Authorization: `Bearer ${token}` } });
        this.applications = res.data;
      }
    },
    mounted() { this.fetchHistory(); }
  };
  </script>