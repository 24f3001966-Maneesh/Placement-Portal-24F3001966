<template>
  <div class="container mt-5 mb-5">
    <div class="row justify-content-center">
      <div class="col-md-8">
        <div class="d-flex justify-content-between mb-4">
          <router-link to="/student/dashboard" class="btn btn-outline-dark shadow-sm">&laquo; Back to Dashboard</router-link>
        </div>
        
        <div v-if="isLoading" class="text-center py-5">
          <div class="spinner-border text-primary"></div>
        </div>

        <div v-else-if="drive" class="card shadow border-0">
          <div class="card-header bg-dark text-white p-4 d-flex justify-content-between align-items-center">
            <div>
              <h3 class="fw-bold mb-1">{{ drive.job_title }}</h3>
              <h6 class="text-light opacity-75 mb-0">{{ drive.company_name }} • {{ drive.drive_name }}</h6>
            </div>
            <span v-if="drive.has_applied" class="badge bg-success fs-6">Already Applied</span>
          </div>
          
          <div class="card-body p-4">
            <div class="row mb-4 text-center border-bottom pb-4">
              <div class="col-3 border-end">
                <div class="small text-muted text-uppercase mt-1">Salary</div>
                <div class="fw-bold fs-5 text-success">₹{{ drive.salary }} LPA</div>
              </div>
              <div class="col-3 border-end">
                <div class="small text-muted text-uppercase mt-1">Location</div>
                <div class="fw-bold fs-5">{{ drive.location }}</div>
              </div>
              <div class="col-3 border-end">
                <div class="small text-muted text-uppercase mt-1">Min CGPA</div>
                <div class="fw-bold fs-5" :class="isEligible ? 'text-dark' : 'text-danger'">
                  {{ drive.eligibility_criteria }}
                </div>
              </div>
              <div class="col-3">
                <div class="small text-muted text-uppercase mt-1">Deadline</div>
                <div class="fw-bold fs-5">{{ formatDate(drive.application_deadline) }}</div>
              </div>
            </div>
            
            <h6 class="fw-bold text-dark text-uppercase mb-3">Job Description</h6>
            <p class="text-muted mb-4" style="white-space: pre-wrap;">{{ drive.job_description }}</p>

            <div class="mt-4 pt-4 border-top text-center">
              <div v-if="successMsg" class="alert alert-success">{{ successMsg }}</div>
              <div v-if="errorMsg" class="alert alert-danger">{{ errorMsg }}</div>
              
              <div v-if="!studentIsActive" class="alert alert-danger">
                You are blacklisted and cannot apply for drives.
              </div>
              <div v-else-if="!isEligible" class="alert alert-warning">
                Your CGPA ({{ studentCgpa }}) is below the required minimum ({{ drive.eligibility_criteria }}).
              </div>
              <div v-else-if="drive.has_applied" class="alert alert-info">
                You have already applied for this position. Check your Application History for status updates.
              </div>
              <button v-else @click="applyForDrive" class="btn btn-primary btn-lg px-5 shadow-sm fw-bold" :disabled="isApplying">
                {{ isApplying ? 'Submitting...' : 'Apply for this Position' }}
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
  data() {
    return { 
      drive: null, 
      studentCgpa: 0,
      studentIsActive: true,
      isLoading: true,
      isApplying: false,
      successMsg: '', 
      errorMsg: '' 
    };
  },
  computed: {
    isEligible() {
      if (!this.drive) return false;
      return parseFloat(this.studentCgpa) >= parseFloat(this.drive.eligibility_criteria);
    }
  },
  methods: {
    formatDate(dateString) {
      if (!dateString) return 'N/A';
      return new Date(dateString).toLocaleDateString();
    },
    async fetchDrive() {
      try {
        const token = localStorage.getItem('access_token');
        const driveId = this.$route.params.id;
        const res = await axios.get(`http://127.0.0.1:5000/api/student/drives/${driveId}`, { 
          headers: { Authorization: `Bearer ${token}` } 
        });
        
        this.drive = res.data.drive;
        this.studentCgpa = res.data.student_cgpa;
        this.studentIsActive = res.data.student_is_active;
      } catch (e) {
        this.errorMsg = "Failed to load drive details.";
      } finally {
        this.isLoading = false;
      }
    },
    async applyForDrive() {
      this.isApplying = true;
      this.errorMsg = '';
      try {
        const token = localStorage.getItem('access_token');
        await axios.post('http://127.0.0.1:5000/api/student/apply', 
          { drive_id: this.drive.id }, 
          { headers: { Authorization: `Bearer ${token}` } }
        );
        this.successMsg = "Application submitted successfully!";
        this.drive.has_applied = true; // Update UI immediately
      } catch (e) {
        this.errorMsg = e.response?.data?.message || "Failed to apply.";
      } finally {
        this.isApplying = false;
      }
    }
  },
  mounted() { this.fetchDrive(); }
};
</script>
