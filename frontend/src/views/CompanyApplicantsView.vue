<template>
  <div class="container mt-4 mb-5">
    <div class="d-flex justify-content-between align-items-center mb-4">
      <h2 class="fw-bold text-dark">Drive Applicants</h2>
      <router-link to="/company/dashboard" class="btn btn-info text-white shadow-sm">&laquo; Back to Dashboard</router-link>
    </div>

    <div class="card shadow-sm border-0">
      <div class="table-responsive">
        <table class="table table-hover align-middle mb-0">
          <thead class="table-light">
            <tr>
              <th>Student Name</th>
              <th>Dept / ID</th>
              <th>CGPA</th>
              <th>Status</th>
              <th style="width: 250px;">Update Selection</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="app in applicants" :key="app.id">
              <td>
                <span class="fw-bold text-primary">{{ app.student_name || 'Student' }}</span><br>
                <small class="text-muted">App ID: {{ app.id }}</small>
              </td>
              <td>{{ app.department }}<br><small>{{ app.student_id_number }}</small></td>
              <td><span class="badge bg-light text-dark border">{{ app.cgpa }}</span></td>
              <td>
                <span class="badge" :class="{'bg-success': app.status === 'selected', 'bg-primary': app.status === 'shortlisted', 'bg-danger': app.status === 'rejected', 'bg-secondary': app.status === 'Applied'}">
                  {{ app.status }}
                </span>
              </td>
              <td>
                <div class="d-flex gap-2" v-if="app.status !== 'selected'">
                  <select v-model="app.tempStatus" class="form-select form-select-sm">
                    <option value="shortlisted">Shortlist</option>
                    <option value="selected">Select</option>
                    <option value="rejected">Reject</option>
                  </select>
                  <button @click="updateStatus(app)" class="btn btn-dark btn-sm">Update</button>
                </div>
              </td>
            </tr>
            <tr v-if="applicants.length === 0">
              <td colspan="5" class="text-center text-muted py-4">No applications received yet.</td>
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
  name: 'CompanyApplicantsView',
  data() { return { applicants: [] }; },
  methods: {
    async fetchApplicants() {
      const token = localStorage.getItem('access_token');
      const driveId = this.$route.params.id;
      const res = await axios.get(`http://127.0.0.1:5000/api/company/drives/${driveId}/applications`, { 
        headers: { Authorization: `Bearer ${token}` } 
      });
      this.applicants = res.data.map(a => ({ ...a, tempStatus: a.status }));
    },
    async updateStatus(app) {
      const token = localStorage.getItem('access_token');
      const driveId = this.$route.params.id;
      // Fixed the URL to match the backend /applications PATCH endpoint
      await axios.patch(`http://127.0.0.1:5000/api/company/drives/${driveId}/applications`, 
        { application_id: app.id, status: app.tempStatus }, 
        { headers: { Authorization: `Bearer ${token}` } }
      );
      this.fetchApplicants();
    }
  },
  mounted() { this.fetchApplicants(); }
};
</script>

  

