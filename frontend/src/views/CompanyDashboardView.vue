<template>
  <div class="container mt-4 mb-5">
    <div class="d-flex justify-content-between align-items-center mb-4">
      <h2 v-if="companyData" class="fw-bold text-dark">Welcome, {{ companyData.company_name }}</h2>
      <div class="d-flex gap-2">
        <router-link to="/company/profile" class="btn btn-outline-primary shadow-sm">
          Edit Profile
        </router-link>
      </div>
    </div>

    <div v-if="isLoading" class="text-center py-5">
      <div class="spinner-border text-primary" role="status"></div>
    </div>

    <div v-else>
      <div v-if="errorMessage" class="alert alert-danger">{{ errorMessage }}</div>
      <div v-if="successMessage" class="alert alert-success">{{ successMessage }}</div>
      
      <div v-if="companyData && !companyData.is_active" class="alert alert-danger shadow-sm mb-4">
        <strong>Account Restricted:</strong> Your company profile is currently suspended. You cannot create or manage drives.
      </div>

      <!-- ACTIVE DRIVES SECTION -->
      <div class="card shadow-sm border-0 mb-5">
        <div class="card-header bg-white d-flex justify-content-between align-items-center py-3">
          <h5 class="mb-0 fw-bold text-success">Active Drives</h5>
          <router-link v-if="companyData && companyData.is_active && companyData.approval_status === 'approved'" 
                       to="/company/create-drive" 
                       class="btn btn-success btn-sm shadow-sm">
            + Create New Drive
          </router-link>
          <span v-else class="badge bg-danger-subtle text-danger border border-danger px-2 py-1 small">
            Creation Disabled
          </span>
        </div>

        <div class="table-responsive p-0">
          <table class="table table-hover align-middle mb-0">
            <thead class="table-light">
              <tr>
                <th class="ps-3">Drive Name</th>
                <th>Job Title</th>
                <th>Status</th>
                <th class="text-end pe-4">Actions</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="drive in activeDrives" :key="drive.id">
                <td class="ps-3 fw-bold text-dark">{{ drive.drive_name }}</td>
                <td>{{ drive.job_title }}</td>
                <td>
                  <span class="badge" :class="drive.status === 'approved' ? 'bg-success' : 'bg-warning text-dark'">
                    {{ drive.status }}
                  </span>
                </td>
                <td class="text-end pe-4">
                  <div class="d-inline-flex gap-2">
                    <router-link :to="'/company/drive/' + drive.id + '/applicants'" class="btn btn-outline-primary btn-sm">
                      Applicants
                    </router-link>
                    <router-link :to="'/company/edit-drive/' + drive.id" class="btn btn-outline-secondary btn-sm">
                      Edit
                    </router-link>
                    <button @click="updateDriveStatus(drive.id, 'closed')" class="btn btn-danger btn-sm">
                      Close
                    </button>
                  </div>
                </td>
              </tr>
              <tr v-if="activeDrives.length === 0">
                <td colspan="4" class="text-center text-muted py-4">No active drives available.</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- CLOSED DRIVES SECTION -->
      <div class="card shadow-sm border-0 mb-4">
        <div class="card-header bg-light py-3">
          <h5 class="mb-0 fw-bold text-secondary">Past / Closed Drives</h5>
        </div>
        <div class="table-responsive p-0">
          <table class="table table-hover align-middle mb-0 text-muted">
            <thead class="table-light">
              <tr>
                <th class="ps-3">Drive Name</th>
                <th>Job Title</th>
                <th>Status</th>
                <th class="text-end pe-4">Actions</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="drive in closedDrives" :key="drive.id">
                <td class="ps-3">{{ drive.drive_name }}</td>
                <td>{{ drive.job_title }}</td>
                <td><span class="badge bg-secondary">Closed</span></td>
                <td class="text-end pe-4">
                  <div class="d-inline-flex gap-2">
                    <router-link :to="'/company/drive/' + drive.id + '/applicants'" class="btn btn-outline-dark btn-sm">
                      History
                    </router-link>
                    <button v-if="companyData && companyData.is_active" @click="updateDriveStatus(drive.id, 'pending')" class="btn btn-outline-info btn-sm">
                      Reopen
                    </button>
                  </div>
                </td>
              </tr>
              <tr v-if="closedDrives.length === 0">
                <td colspan="4" class="text-center py-4">No past drives on record.</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  name: 'CompanyDashboardView',
  data() {
    return {
      companyData: null,
      activeDrives: [],
      closedDrives: [],
      isLoading: true,
      errorMessage: '',
      successMessage: ''
    };
  },
  methods: {
    async fetchDashboard() {
      this.isLoading = true;
      try {
        const token = localStorage.getItem('access_token');
        const res = await axios.get('http://127.0.0.1:5000/api/company/dashboard', {
          headers: { Authorization: `Bearer ${token}` }
        });
        
        this.companyData = res.data.company;
        this.activeDrives = res.data.active_drives || [];
        this.closedDrives = res.data.closed_drives || [];
      } catch (err) {
        this.errorMessage = "Failed to load dashboard data.";
      } finally {
        this.isLoading = false;
      }
    },
    async updateDriveStatus(driveId, newStatus) {
      try {
        const token = localStorage.getItem('access_token');
        await axios.patch(`http://127.0.0.1:5000/api/company/drives/${driveId}`, 
          { status: newStatus },
          { headers: { Authorization: `Bearer ${token}` } }
        );
        this.successMessage = `Drive successfully ${newStatus}.`;
        this.fetchDashboard();
      } catch (err) {
        this.errorMessage = "Failed to update drive status.";
      }
    }
  },
  mounted() {
    this.fetchDashboard();
  }
};
</script>


