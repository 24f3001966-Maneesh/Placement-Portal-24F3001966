<template>
  <div class="container mt-4 mb-5">
    <div class="d-flex justify-content-between align-items-center mb-4">
      <h2 class="fw-bold text-dark">Manage Placement Drives</h2>
      <router-link to="/admin/dashboard" class="btn btn-outline-dark btn-sm shadow-sm">&laquo; Back to Dashboard</router-link>
    </div>

    <div v-if="errorMessage" class="alert alert-danger">{{ errorMessage }}</div>
    <div v-if="successMessage" class="alert alert-success">{{ successMessage }}</div>

    <div class="card shadow-sm border-0">
      <div v-if="isLoading" class="text-center py-5">
        <div class="spinner-border text-primary" role="status"></div>
      </div>
      <div v-else class="table-responsive">
        <table class="table table-hover align-middle mb-0">
          <thead class="bg-light text-muted small text-uppercase">
            <tr>
              <th class="ps-4">Drive Detail</th>
              <th>Company</th>
              <th>Salary & Location</th>
              <th class="text-center">Status</th>
              <th class="text-end pe-4">Actions</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="drive in drives" :key="drive.id">
              <td class="ps-4">
                <div class="fw-bold text-dark">{{ drive.job_title }}</div>
                <small class="text-muted">{{ drive.drive_name }}</small>
              </td>
              <td><div class="fw-bold">{{ drive.company_name }}</div></td>
              <td>₹{{ drive.salary }} LPA <br><small class="text-muted">{{ drive.location }}</small></td>
              <td class="text-center">
                <span class="badge" 
                      :class="{'bg-warning text-dark': drive.status === 'pending', 'bg-success': drive.status === 'approved', 'bg-secondary': drive.status === 'closed', 'bg-danger': drive.status === 'rejected'}">
                  {{ drive.status }}
                </span>
              </td>
              <td class="text-end pe-4">
                <router-link :to="'/admin/drives/' + drive.id + '/applications'" class="btn btn-sm btn-info text-white shadow-sm px-3 me-2 mb-1">
                  View Applications
                </router-link>

                <div v-if="drive.status === 'pending'" class="d-inline-flex gap-2 mb-1">
                  <button @click="updateDrive(drive.id, 'approved')" class="btn btn-sm btn-primary shadow-sm">Approve</button>
                  <button @click="updateDrive(drive.id, 'rejected')" class="btn btn-sm btn-danger shadow-sm">Reject</button>
                </div>
                <button v-else-if="drive.status === 'approved'" @click="updateDrive(drive.id, 'closed')" class="btn btn-sm btn-secondary shadow-sm mb-1">
                  Close Drive
                </button>
              </td>
            </tr>
            <tr v-if="drives.length === 0">
              <td colspan="5" class="text-center py-5 text-muted">No drives found.</td>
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
  name: 'AdminManageDrivesView',
  data() {
     return { drives: []
      , isLoading: true, 
      errorMessage: '', 
      successMessage: '' };
     },
  methods: {
    async fetchDrives() {
      try {
        const token = localStorage.getItem('access_token');
        const res = await axios.get('http://127.0.0.1:5000/api/admin/drives', { headers: { Authorization: `Bearer ${token}` } });
        this.drives = res.data;
      } catch (e) { this.errorMessage = res.data.message; }
      finally { this.isLoading = false; }
    },
    async updateDrive(id, action) {
      try {
        const token = localStorage.getItem('access_token');
        const res =await axios.patch(`http://127.0.0.1:5000/api/admin/drives/${id}`, { action }, { headers: { Authorization: `Bearer ${token}` } });
        this.successMessage = res.data.message;
        this.fetchDrives();
      } catch (e) { this.errorMessage = res.data.message; }
    }
  },
  mounted() { 
    this.fetchDrives(); 
  }
};
</script>
  